# Teorías de información, predicción y compresión como «ley» de la belleza musical

Notas de investigación (16-12-2026). Convención de etiquetas: **[PROBADO]** = teorema matemático o resultado formal; **[EMPÍRICO]** = hay datos con oyentes o corpus que lo apoyan; **[ESPECULATIVO]** = propuesta sin validar o idea de frontera. Notación: X_t es el evento en t; X⃖_t, el pasado; X⃗_t, el futuro; H, entropía de Shannon; I, información mutua; K, complejidad de Kolmogorov.

## 1. Schmidhuber: el «progreso de compresión» (2008–2009 y 2026)

### Takeaway
Es la propuesta más audaz y la más general. La belleza es la compresibilidad *subjetiva*, y el interés es su **derivada temporal**, la velocidad a la que el observador aprende a comprimir. No fija ninguna «razón ideal» entre orden y complejidad. No encontré ninguna prueba empírica con música, ni del autor ni de terceros. Aplicada a partituras, la teoría sigue siendo **[ESPECULATIVO]**.

### Cited Findings
- **Enunciado formal.** La belleza subjetiva B(D, O(t)) de un dato D para un observador O en el instante t va ligada al número de bits que necesita su compresor adaptativo actual para codificar D. Entre patrones comparables, el más bello es el de descripción más corta dado el código del observador. El texto dice literalmente «proporcional al número de bits», pero todo el desarrollo trata la descripción más corta como la más bella: la belleza crece al bajar el número de bits. — [Schmidhuber, arXiv:0812.4360, §2.3](https://arxiv.org/pdf/0812.4360)
- **El interés es la derivada**: I(D, O(t)) ∼ ∂B(D, O(t))/∂t, «la pendiente de la curva de aprendizaje». Lo bello solo interesa mientras su regularidad no se ha asimilado del todo. — [arXiv:0812.4360, §2.4, ec. 1](https://arxiv.org/pdf/0812.4360)
- **Versión discreta, la recompensa de curiosidad**: r_int(t+1) = f[C(p(t), h(≤t+1)), C(p(t+1), h(≤t+1))]. La forma más obvia es f(a, b) = a − b. C(p, h) es el rendimiento del compresor p sobre la historia h, por ejemplo C_l = l(p), con K*(h) como límite. También hay una versión que penaliza el tiempo: C_lτ = l(p) + log τ(p, h). Lo que se premia es la **mejora** del compresor sobre la misma historia, no su rendimiento. — [arXiv:0812.4360, apéndices A.3–A.5, ec. 3–6](https://arxiv.org/pdf/0812.4360)
- **La sección de música (§2.11)**: el oyente debería elegir una canción «lo bastante desconocida» para tener armonías, melodías o ritmos algo inesperados, pero «lo bastante familiar» para reconocer pronto una regularidad nueva que se puede aprender. Lo aburrido es lo que parece arbitrario o demasiado difícil de entender. Para explicar que el dodecafonismo sea menos popular, el texto apela a la dependencia del observador: quien conoce sus reglas lo aprecia más. — [arXiv:0812.4360, §2.11](https://arxiv.org/pdf/0812.4360)
- **Rechazo explícito de Birkhoff, Bense y Moles (§2.13)**: no hay una «razón ideal» objetiva entre lo esperado y lo inesperado. La medida es dinámica y depende del conocimiento previo del observador y de los límites de su algoritmo de aprendizaje. — [arXiv:0812.4360, §2.13](https://arxiv.org/pdf/0812.4360)
- **Formalización reciente**: Herrmann y Schmidhuber (mayo de 2026) definen el interés como una heurística inductiva del progreso de compresión *futuro*, con complejidad de Kolmogorov y estadística algorítmica. Según el resumen, el progreso futuro esperado depende exponencialmente del tiempo transcurrido desde el último avance, y lo confirman experimentalmente en tres paradigmas computacionales universales. No mencionan la música. — [arXiv:2605.14831](https://arxiv.org/abs/2605.14831)
- **Una hipótesis derivada para la música**: las obras maestras perdurables serían, pese a su complejidad aparente, muy compresibles sin pérdida. Se publicó como hipótesis, sin datos. — [BMC Research Notes 4:9 (2011)](https://link.springer.com/article/10.1186/1756-0500-4-9)

### Inferences
- La predicción cuantitativa que se puede comprobar en una partitura es que, en una pieza buena, la **pérdida de un modelo que aprende en línea** baja de forma sostenida a lo largo de la obra (la «curva de aprendizaje intra-obra»). Esa caída no debería ser ni nula (pieza trivial o ya aprendida) ni imposible (pieza que parece aleatoria). Se opera con la codificación precuencial: con L_t(x) = −log p_θt(x) y un modelo que se actualiza tras cada nota, el progreso de compresión acumulado en el compás k es Σ_{x ∈ h≤k} [L_{θ_antes}(x) − L_{θ_después}(x)].
- La teoría predice además un **efecto de la forma**: las reexposiciones deberían comprimirse mucho mejor que en la primera escucha (progreso ganado), y las variaciones, sumar progreso nuevo. Esto conecta directamente con el hallazgo del proyecto de que «el maestro repite en bloque con un cambio colocado».
- Al depender del observador, la teoría no da una ley universal: exige fijar un modelo de oyente (por ejemplo, IDyOM entrenado con un corpus tonal). La teoría no es falsable sin ese observador de referencia.

### Gaps
- No encontré ningún experimento, ni de Schmidhuber ni de otros, que mida el progreso de compresión en música y lo compare con juicios de oyentes o con el canon. La hipótesis de 2011 no tiene validación publicada localizable.
- No pude leer el texto completo del artículo de 2026 para dar su definición formal exacta.

## 2. Complejidad algorítmica, profundidad lógica, complejidad efectiva y complejidad estadística

### Takeaway
Las cuatro medidas están bien definidas en teoría **[PROBADO]**, pero en música apenas se han usado para *clasificar* (por compositor o estilo) y nunca para separar lo genial de lo corriente. Las dos que mejor encajan con la intuición de que la belleza está entre el orden y el azar, la complejidad efectiva y la estadística, son las que menos se han aplicado a la música.

### Cited Findings
- **Kolmogorov (K)** no es computable; en la práctica se aproxima con la longitud comprimida. Cilibrasi y Vitányi agruparon por compositor ficheros MIDI casi todos clásicos con la distancia de compresión normalizada. Un trabajo posterior, con 57 MIDI de tres compositores, alcanzó un 79 % de acierto. — [Cilibrasi y Vitányi, «Algorithmic Clustering of Music», arXiv:cs/0303025](https://arxiv.org/pdf/cs/0303025); [Abdullah et al. 2005](https://web.itu.edu.tr/~cataltepe/pdf/2005_MusicConf_Abdullah.pdf)
- La **compresión LZ78** de 60 melodías irlandesas da razones de compresión entre ~4,92 y 2. Es una descripción del corpus, no un juicio de calidad. — [McGettrick, arXiv:2407.12000](https://arxiv.org/html/2407.12000v1)
- **Profundidad lógica (Bennett)**: es el tiempo mínimo T(p) que tarda en producir x un programa p cuya longitud no excede K_U(x) en más de s bits. Lo complejo es lo que tiene una historia causal larga. **Complejidad efectiva (Gell-Mann y Lloyd)**: es el contenido algorítmico de las *regularidades* solamente, de modo que el azar puro tiene complejidad efectiva baja aunque su K sea alta. **Relación demostrada**: si la complejidad efectiva supera cierto umbral explícito, la profundidad es astronómicamente grande. — [Ay, Müller y Szkoła, arXiv:0810.5663 (IEEE Trans. Inf. Theory 2010)](https://arxiv.org/pdf/0810.5663)
- **Complejidad estadística (Crutchfield)**: la ε-máquina es el predictor óptimo de tamaño mínimo y es única salvo equivalencia. C_μ es la información que el proceso debe guardar para transmitir del pasado al futuro. No hay un método general para construir ε-máquinas, y no encontré ninguna aplicación a melodías. — [Shalizi y Crutchfield, arXiv:cond-mat/9907176](https://arxiv.org/pdf/cond-mat/9907176); [Crutchfield, revisión de 2012](https://www.cs.princeton.edu/courses/archive/fall24/cos597C/bib2/Crutchfield2012review.pdf); [revisión de aprendizaje no supervisado, arXiv:2307.10993](https://arxiv.org/pdf/2307.10993)
- **Información predictiva (Bialek, Nemenman y Tishby 2001)**: es la información mutua entre pasado y futuro, I_pred(T). Es subextensiva, lim I_pred(T)/T = 0, y vale cero en los procesos i.i.d. Su parte divergente es, según los autores, la medida única de complejidad (crece como log T cuando hay que aprender un número finito de parámetros, y como potencia si el modelo crece). Esa unicidad se ha discutido. — [Bialek, Nemenman y Tishby, arXiv:physics/0007070 (Neural Computation 13, 2001)](https://arxiv.org/abs/physics/0007070); [Bialek y Tishby, arXiv:cond-mat/9902341](https://arxiv.org/pdf/cond-mat/9902341); [crítica en arXiv:1012.1890](https://arxiv.org/pdf/1012.1890)
- Abdallah y Plumbley definen la **información de enlace** (*binding information*) como medida de estructura y la comparan con la entropía en exceso, la información predictiva y la multiinformación. En variables binarias, la maximizan los procesos de **paridad**, un resultado que los propios autores discuten como limitación de la medida. — [arXiv:1012.1890](https://arxiv.org/abs/1012.1890)
- **Red de transiciones de Bach**: en 337 obras de Bach, tratadas como redes de notas con transiciones, la entropía de la red es mayor que la de redes aleatorias comparables, por la heterogeneidad de los grados. Los corales tienen la entropía más baja y las tocatas y los preludios la más alta. Un modelo de percepción imperfecta sugiere que la estructura favorece una comunicación eficiente. — [Kulkarni, David, Lynn y Bassett, Phys. Rev. Research 6, 013136 (2024)](https://link.aps.org/doi/10.1103/PhysRevResearch.6.013136); [arXiv:2301.00783](https://arxiv.org/abs/2301.00783)
- **Memoria estadística en el clasicismo**: 605 MIDI de sonatas y cuartetos de Mozart, Haydn, Beethoven y Schubert, con la voz superior. Las cadenas de Markov de orden alto ajustan bastante mejor que las de orden bajo en Beethoven, Haydn y Schubert, pero no en Mozart. Usan además la información mutua con retardo y modelos MTD. — [Chen-Plotkin, Kulkarni y Bassett, arXiv:2509.24172 (2025)](https://arxiv.org/abs/2509.24172)
- **Perfiles de información del repertorio pianístico** (1238 piezas de 15 compositores de MAESTRO): la entropía armónica varía poco entre compositores (3,33–3,86 bits). Los neoclásicos contemporáneos (Richter, Frahm, Glass, Arnalds, Jóhannsson) ajustan mejor a Zipf en las transiciones (R² medio 0,78) que los históricos (0,46): un vocabulario más compacto y regular. No mide calidad ni recepción. — [arXiv:2605.06685 (2026)](https://arxiv.org/abs/2605.06685)

### Inferences
- Ninguna medida algorítmica tiene validación como juez de calidad. Las que hay **distinguen estilo y procedencia**, no excelencia. Es lo mismo que el proyecto ya observó con sus propios jueces: «separa procedencia, no calidad».
- La rama neoclásica de 2026 es útil para el proyecto, que acepta el neoclásico: un R² de Zipf alto y una entropía de transiciones baja son una **firma de minimalismo**. Pueden servir para detectar el «compositor menor» que repite y deja el bajo clavado, no para premiar.
- La complejidad efectiva y C_μ son las candidatas teóricas a una «ley» de belleza en forma de U invertida: valen cero tanto en el orden total como en el azar total. Nadie las ha medido en un corpus con juicios estéticos **[ESPECULATIVO]**.

### Gaps
- No encontré ninguna ε-máquina, ninguna C_μ y ninguna medida de profundidad lógica calculada sobre partituras.
- No encontré estudios del cuello de botella de información (*information bottleneck*) aplicado a la estética musical.
- No encontré ningún estudio que relacione la compresibilidad de una partitura con el canon, la fama o los juicios de calidad.

## 3. Dinámica de la información: Abdallah y Plumbley, la tasa de información predictiva (PIR)

### Takeaway
La PIR es la candidata más concreta a «cantidad que maximiza la buena música» dentro de la teoría de la información. Mide cuánto cambia cada nota las expectativas del futuro, más allá de lo que ya decía el pasado. Se propuso explícitamente como explicación de la U invertida. Los datos con oyentes no se llegaron a publicar en lo que pude leer, y en los procesos gaussianos la medida tiene un comportamiento patológico. Como ley de calidad, es **[ESPECULATIVO]**.

### Cited Findings
- **Definiciones** (proceso estacionario μ):
  - tasa de entropía: h_μ = H(X_t | X⃖_t);
  - tasa de multiinformación (redundancia): ρ_μ = I(X_t; X⃖_t) = H(X_t) − h_μ;
  - tasa de entropía residual (o de borrado): r_μ = H(X_t | X⃖_t, X⃗_t);
  - **PIR**: b_μ = I(X_t; X⃗_t | X⃖_t) = H(X⃗_t | X⃖_t) − H(X⃗_t | X_t, X⃖_t);
  - descomposición: h_μ = r_μ + b_μ y H(X_0) = ρ_μ + r_μ + b_μ.

  — [Abdallah y Plumbley, «Predictive Information Rate in Discrete-time Gaussian Processes», arXiv:1206.0304, ec. 1–4](https://ar5iv.labs.arxiv.org/html/1206.0304)
- **Hipótesis original (2009)**: la PIR, aplicada a cadenas de Markov, podría explicar la U invertida que suele aparecer entre las medidas simples de aleatoriedad, como la tasa de entropía, y los juicios de calidad. La probaron con secuencias generadas y con dos piezas minimalistas de Philip Glass. — [Abdallah y Plumbley, «Information dynamics», Connection Science 2009](https://core.ac.uk/download/30696123.pdf) (texto completo inaccesible: error 403; resumen tomado del buscador)
- **Patología en los procesos gaussianos**: la PIR es **no acotada** en los procesos MA(N) y se maximiza en procesos AR muy «suaves», con varios polos en frecuencia cero (en AR(2), en ψ₁ = ±2, ψ₂ = −1: una suma acumulada de ruido browniano). Los autores lo leen como que esos procesos son «los más interesantes». — [arXiv:1206.0304](https://ar5iv.labs.arxiv.org/html/1206.0304)
- **El Triángulo melódico**: es una interfaz cuyos ejes son la redundancia, la tasa de entropía y la PIR. Una esquina da melodías aleatorias y otra, patrones periódicos. Los estudios piloto y una app para Android con un botón de «me gusta» buscaban relacionar estas medidas con las preferencias, pero no encontré los resultados publicados. — [Ekeus, Abdallah, Plumbley y McOwan, AIIDE 2012](https://ojs.aaai.org/index.php/AIIDE/article/view/12558); [«How Predictable Do We Like Our Music?»](https://core.ac.uk/works/133140885)

### Inferences
- En una partitura, la PIR de cada nota se puede estimar con cualquier modelo predictivo: b_t ≈ D_KL(p(X⃗ | X⃖, x_t) ‖ p(X⃗ | X⃖)), aproximando el futuro con un horizonte de 1 a 4 eventos. Es casi una «sorpresa bayesiana sobre el futuro».
- La patología gaussiana avisa de que **maximizar la PIR sin restricciones premia lo degenerado**: líneas muy suaves o paridades. Como cualquier medida única, haría falta acotarla, con la PIR media dentro de una banda o la PIR repartida entre niveles. Encaja con la idea del proyecto de que el maestro está «en una banda».
- La hipótesis de 2009 predice algo comprobable: en un corpus de piezas cortas, los juicios de calidad deberían correlacionar mejor con la PIR media que con h_μ, y de forma monótona, sin U invertida.

### Gaps
- No pude leer el artículo de 2009. No confirmo qué piezas de Glass se usaron ni el resultado de detectar fronteras estructurales con picos de información.
- No encontré los resultados de preferencia del Triángulo melódico ni de la app.

## 4. Sorpresa, incertidumbre y placer: la evidencia empírica más sólida

### Takeaway
Es la parte con mejores datos **[EMPÍRICO]**. El placer musical depende **no linealmente de la sorpresa (IC) y de la incertidumbre (entropía) a la vez**, medidas con IDyOM u otros modelos de expectativa. Es una superficie en forma de silla de montar, no una U simple. Pero los resultados son de acordes o melodías breves y de placer momentáneo, no de calidad de obras enteras.

### Cited Findings
- **Cheung et al. 2019**: con un modelo de aprendizaje automático cuantificaron la incertidumbre y la sorpresa de 80 000 acordes de canciones del Billboard. El placer fue máximo con *baja incertidumbre y alta sorpresa* (un acorde inesperado tras un contexto predecible) y con *alta incertidumbre y baja sorpresa* (un acorde que confirma la expectativa en un contexto ambiguo). La amígdala, el hipocampo y la corteza auditiva reflejan esa interacción; el núcleo accumbens solo refleja la incertidumbre. — [Cheung, Harrison, Meyer, Pearce, Haynes y Koelsch, Current Biology 29(23):4084–4092 (2019)](https://pubmed.ncbi.nlm.nih.gov/31708393/); [nota del Max Planck](https://www.cbs.mpg.de/music-pleasure-in-pop-songs)
- **Gold et al. 2019**: con música real sin alterar, la entropía como medida de incertidumbre y la sorpresa (IC) estimadas, encontraron zonas óptimas de predictibilidad y de incertidumbre para el gusto, y lo relacionaron con la recompensa intrínseca del aprendizaje. Sigue la idea del Wundt y Berlyne de la complejidad intermedia. — [Gold, Pearce, Mas-Herrero, Dagher y Zatorre, J. Neurosci. 39(47):9397–9409 (2019)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6867811); continuación con fMRI naturalista: [Frontiers in Neuroscience 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10503533)
- **La U invertida en la literatura**: de 57 estudios de 115 años sobre preferencia frente a familiaridad y complejidad, 50 (87,7 %) son compatibles con una U invertida (segmentada), 5 son mixtos y 2 incompatibles. — [Chmiel y Schubert 2017](https://researchers.westernsydney.edu.au/en/publications/back-to-the-inverted-u-for-music-preference-a-review-of-the-liter/). El resumen del buscador sobre otro artículo decía que solo 15 de 57 mostraban efectos Wundt. No pude verificarlo y contradice el resumen de la revisión, así que me quedo con la cifra 50/57 del propio resumen.
- **Contraejemplo**: el gusto aumentó de forma monótona con la escucha repetida en todos los niveles de complejidad, sin U. — [Madison y Schiölde 2017, citado en Frontiers in Neuroscience](https://www.frontiersin.org/journals/neuroscience/articles/10.3389/fnins.2017.00147/full)

### Inferences
- Para el proyecto, la ley más defendible con datos es **local**: P(placer en t) ≈ f(IC_t, H_t), con una interacción negativa entre ambos. Una obra «buena» repartiría los momentos en las dos diagonales: sorpresas en contextos seguros y confirmaciones en contextos inciertos. Medida de prueba: la fracción de eventos con (IC alta, H baja) o (IC baja, H alta) frente a la de (alta, alta), que es caos, y (baja, baja), que es aburrimiento.
- Estos estudios miden el placer de un acorde o un fragmento, no la calidad global. La generalización a la obra entera **[ESPECULATIVO]** necesita agregar a lo largo del tiempo, por ejemplo con la curva de progreso de compresión de la sección 1.

### Gaps
- No pude leer el texto completo de Gold et al. 2019: no tengo los tamaños del efecto ni la forma exacta del ajuste cuadrático.

## 5. Procesamiento predictivo y energía libre: Friston, Koelsch, Vuust, Van de Cruys

### Takeaway
Es un marco conceptual fuerte **[EMPÍRICO en la neurofisiología de la expectativa, ESPECULATIVO como ley estética]**. Lo que añade es la **precisión**: la confianza en las predicciones, como predicción de segundo orden. Y la variante de Van de Cruys sostiene que el afecto positivo es la **tasa de reducción del error de predicción**, una forma análoga, en lenguaje bayesiano, a la derivada de Schmidhuber.

### Cited Findings
- **Koelsch, Vuust y Friston (2019)**: oír música es activo. El oyente genera hipótesis sobre lo que viene y la atención resuelve la incertidumbre. Hay predicciones de primer orden (el contenido) y de segundo orden (la precisión o confianza), y actualizar la precisión permite atender a lo que resuelve la incertidumbre. Los procesos sintácticos ante eventos irregulares estarían relativamente exentos del control predictivo de arriba abajo. — [Trends Cogn. Sci. 23(1):63–77, doi:10.1016/j.tics.2018.10.006](https://stefan-koelsch.de/papers/koelsch_vuust_friston_2018_predictive_processes_and_the_peculiar_case_of_music_trends_in_cognitive_sciences.pdf)
- **Apoyo empírico**: la precisión modula el error de predicción musical, y el efecto es específico de la dimensión manipulada (la altura). — [Quiroga-Martínez et al., bioRxiv 422949](https://www.biorxiv.org/content/10.1101/422949v1.full.pdf+html)
- **Van de Cruys y Wagemans (2011)**: una impredecibilidad temporal es lo que hace posible el placer ante una obra de arte, y el artista dosifica errores de predicción mínimos para que el espectador obtenga su recompensa y no abandone. **Van de Cruys (2017)**: el afecto positivo nace de *tasas positivas de reducción* del error de predicción, y el negativo, de pasar de menos error a más. **Van de Cruys, Bervoets y Moors (2022)**: aprendemos metapredicciones sobre esas tasas. — [Van de Cruys y Wagemans 2011 (i-Perception)](https://lirias.kuleuven.be/retrieve/443336); [Van de Cruys 2017](https://lirias.kuleuven.be/retrieve/503239); [Van de Cruys et al. 2022](https://fac.ppw.kuleuven.be/okp/_pdf/VandeCruys2022PNILV.pdf); [Van de Cruys, Chamberlain y Wagemans 2017 (arte con emoción negativa)](https://research.gold.ac.uk/id/eprint/19928)
- **Sorpresa bayesiana (Itti y Baldi)**: S(D, M) = KL(P(M|D) ‖ P(M)), lo que cambia la creencia sobre los modelos, no la improbabilidad del dato. Predice la mirada humana con un AUC de ~0,7, frente a ~0,8 de concordancia entre observadores y 0,5 del azar. En TV, el 72 % de los cambios de mirada van a lugares más sorprendentes que la media. No es un estudio de música. — [Itti y Baldi, NIPS 2005](https://proceedings.neurips.cc/paper_files/paper/2005/file/0172d289da48c48de8c5ebf3de9f7ee1-Paper.pdf); [Vision Research 2009](https://pmc.ncbi.nlm.nih.gov/articles/PMC2860069)

### Inferences
- La convergencia es notable: Schmidhuber (dB/dt), Van de Cruys (−d(error)/dt), Gold (la «recompensa del aprendizaje») y Abdallah (la PIR, o información que cambia el futuro) apuntan a una **misma familia de cantidades**: la *velocidad de ganancia del modelo* del oyente, no el nivel de sorpresa. Es la candidata más seria a «ley matemática» **[ESPECULATIVO, pero con convergencia teórica]**.
- La versión operativa en una partitura sería Δ_t = sorpresa bayesiana sobre los parámetros de un modelo que aprende en línea. Se diferencia de la IC porque una nota rara que no enseña nada (ruido) da IC alta pero Δ baja.

### Gaps
- No encontré la formulación cuantitativa del «progreso de aprendizaje» de Oudeyer aplicada a la música, ni una fuente que pudiera leer en esta búsqueda.
- No encontré estudios que comprueben la «tasa de reducción del error» como predictor del gusto en obras musicales completas.

## 6. Estética informacional clásica y moderna: Birkhoff, Bense, Moles, Rigau–Feixas–Sbert

### Takeaway
M = O/C es la «ley» más antigua (Birkhoff, 1928). Bense la tradujo a la teoría de la información y Rigau, Feixas y Sbert la formalizaron con Shannon y Kolmogorov. Solo se ha aplicado a pinturas y no tiene validación con oyentes ni con música **[ESPECULATIVO para la música]**.

### Cited Findings
- Birkhoff propuso en 1928 la medida estética como la razón entre orden y complejidad, y Bense la analizó con la teoría de la información en 1965. Rigau, Feixas y Sbert reinterpretan el orden como la *reducción algorítmica de la incertidumbre* y la complejidad como la *incertidumbre inicial*: M ≈ (H − K)/H, en sus distintas variantes con entropía de Shannon y K. Lo aplican a Mondrian, Pollock y van Gogh. — [Rigau, Feixas y Sbert, Computational Aesthetics 2007](https://diglib.eg.org/items/930abb61-b6b2-42e1-b9b4-c00996ebb08b); [«Informational Aesthetics Measures», IEEE CG&A 28(2):24–34 (2008)](https://dugi-doc.udg.edu/handle/10256/3065)
- Schmidhuber critica estas propuestas porque presuponen una razón ideal y objetiva entre lo esperado y lo inesperado. — [arXiv:0812.4360, §2.13](https://arxiv.org/pdf/0812.4360)

### Inferences
- Para el proyecto, M = O/C equivale a premiar la compresibilidad relativa. Por sí sola, empujaría hacia el «compositor menor» que repite. Es útil como uno de los ejes de un plano, no como juez.

### Gaps
- No encontré ninguna validación de la medida de Birkhoff ni de sus versiones informacionales con música ni con juicios de oyentes. Tampoco las fuentes primarias de Moles (*Théorie de l'information et perception esthétique*) en esta búsqueda.

## 7. Planos de entropía y complejidad y el «borde entre orden y desorden»

### Takeaway
El plano de complejidad y entropía causal (Bandt–Pompe con la complejidad estadística de López-Ruiz o Rosso) distingue estilos y periodos en canciones y en pintura **[EMPÍRICO para la clasificación]**. Nunca se ha mostrado que ordene por calidad.

### Cited Findings
- **Canciones**: con más de 10 000 canciones (audio), entropía de permutación H y complejidad estadística C. El plano discrimina canciones y permite compararlas cuantitativamente, aunque los géneros tienen fronteras difusas. — [Ribeiro, Zunino, Mendes y Lenzi, Physica A 391:2421–2428 (2012), arXiv:1112.2316](https://arxiv.org/abs/1112.2316)
- **Pintura**: ~140 000 cuadros (1031–2016) en el plano H–C. Las obras posteriores a 1950 son más regulares, y los cambios grandes coinciden con el inicio del modernismo (1870) y del posmodernismo (1970). Los estilos se ordenan y agrupan por H y C. — [Sigaki, Perc y Ribeiro, PNAS 115:E8585–E8594 (2018)](https://arxiv.org/abs/1809.05760v1)
- **Definiciones** (de la familia Bandt–Pompe): H_s = S[P]/log(d!), con P la distribución de patrones ordinales de dimensión d, y C = Q_J[P, P_e] · H_s, con Q_J la divergencia de Jensen–Shannon normalizada a la distribución uniforme P_e. C vale cero en el orden total y en el azar total. — [arXiv:1112.2316](https://arxiv.org/abs/1112.2316)

### Inferences
- En partituras cortas, el plano se puede calcular sobre series simbólicas (altura MIDI, intervalos, IOI o duraciones, la línea del bajo) con d = 3 o 4, porque una pieza de 32 compases tiene ~200–400 notas por voz y d! debe ser mucho menor que la longitud. Hipótesis falsable **[ESPECULATIVO]**: las obras reales del mismo carácter ocupan una región compacta del plano, y nuestras piezas o el pastiche del LLM caen fuera, con más entropía en la superficie y menos complejidad en el bajo. Es comparable a la «banda del maestro» que ya mide `evaluador.py`.

### Gaps
- No encontré ningún trabajo de Rosso ni de otros con el plano H–C sobre partituras simbólicas clásicas, ni ninguna relación con juicios de calidad.

## 8. Cantidades que la gran música maximizaría: propuestas audaces

### Takeaway
No hay ninguna con datos. Lo que sigue es la **frontera especulativa**, ordenada de más a menos defendible según lo encontrado.

### Cited Findings
- **Máxima PIR** (Abdallah y Plumbley 2009): conjeturada, sin validación publicada localizada, y patológica en los procesos gaussianos. — [Connection Science 2009](https://core.ac.uk/download/30696123.pdf); [arXiv:1206.0304](https://ar5iv.labs.arxiv.org/html/1206.0304)
- **Máximo progreso de compresión** (Schmidhuber): sin pruebas con música. — [arXiv:0812.4360](https://arxiv.org/pdf/0812.4360)
- **Compresibilidad alta pese a la complejidad aparente** en las obras maestras: es una hipótesis. — [BMC Res. Notes 4:9](https://link.springer.com/article/10.1186/1756-0500-4-9)
- **Más información que lo aleatorio con la misma estructura, y eficiencia comunicativa** (red de Bach): hay datos de un solo compositor, sin grupo de control de «música corriente». — [Kulkarni et al. 2024](https://arxiv.org/abs/2301.00783)
- **Flujo de información entre voces (transferencia de entropía)**: solo se ha estudiado en la improvisación, entre dos músicos o entre un humano y un agente. Gokul, Francis y Dubnov proponen el flujo total de información como indicador de co-creatividad, estimado con modelos generativos porque la transferencia de entropía es muy difícil de estimar en datos de alta dimensión. — [arXiv:2402.06810](https://arxiv.org/abs/2402.06810); [Nakayama, Soman y Porfiri, Entropy 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7516664)

### Inferences (todas [ESPECULATIVO], formuladas para que se puedan comprobar)
1. **Sorpresa equilibrada entre niveles jerárquicos.** Sea IC_ℓ la información media en el nivel ℓ (nota, motivo, frase, sección; por ejemplo, IDyOM a cada nivel o un modelo sobre un reducido de Schenker o de esqueleto). La hipótesis es que el maestro tiene la *superficie quieta y la estructura activa*: IC baja en la nota y IC o PIR altas en la frase y la sección. El pastiche tiene IC alta en la superficie y baja en la estructura, y el compositor menor, baja en las dos. Es la traducción informacional de la «banda» que ya encontró el proyecto (superficie quieta, estructura activa).
2. **Transferencia de entropía entre la melodía y el bajo.** TE_{bajo→mel} = I(M_t; B⃖_t | M⃖_t). La predicción es que en el maestro el flujo va en ambas direcciones y es moderado: el bajo «conversa». En el menor, TE ≈ 0 porque el bajo está clavado o en plantilla. En el pastiche, la TE es alta pero ruidosa. Conecta con la capa decisiva del proyecto, «el bajo como línea».
3. **El perfil temporal del progreso de compresión** como firma de la forma: picos en las entradas de material nuevo y «cobros» en las reexposiciones. El maestro maximizaría el progreso *integrado* sin que la pérdida final llegue al mínimo, es decir, sin volverse trivial.
4. **La razón PIR/h_μ** (la fracción de la entropía que es informativa sobre el futuro, frente a r_μ, que es ruido). La predicción es que es más alta en el maestro con la misma h_μ. Esto evita la patología de maximizar la PIR en bruto.
5. **Complejidad efectiva o C_μ máxima con la longitud fijada.** Un estimador práctico es el número de estados causales de un CSSR o un modelo bayesiano de orden variable entrenado en la obra, frente a la longitud comprimida. Es la versión rigurosa de «el borde entre orden y desorden».

### Gaps
- No encontré ningún estudio que aplique la transferencia de entropía entre voces a la polifonía escrita (corales de Bach, cuartetos).
- No encontré ningún estudio que compare una medida informacional en *obras maestras frente a obras corrientes del mismo estilo* con juicios de oyentes. Es el hueco central: toda la evidencia de calidad que hay es de placer local (sección 4) o de clasificación de estilos (secciones 2 y 7).

## 9. Qué haría falta para comprobarlo con partituras de música de cámara breve (síntesis operativa)

### Takeaway
Ninguna teoría está validada como juez de calidad. Las tres con más fundamento para probarlas con los datos del proyecto son: (a) la superficie conjunta IC × entropía (Cheung y Gold, la única con datos de placer); (b) el progreso de compresión o la sorpresa bayesiana sobre los parámetros (la convergencia de Schmidhuber, Van de Cruys y Friston); (c) la PIR acotada o la razón PIR/h_μ (Abdallah). El plano H–C y la red de Bassett sirven como diagnóstico de estilo.

### Cited Findings
- Los modelos de expectativa de referencia, IDyOM y sus variantes (n-gramas de múltiples puntos de vista, con la entropía cruzada como criterio y correlato de la expectativa), son los que usan Gold y Cheung. — [Pearce, IDyOM, descrito en CMMR 2023](https://zenodo.org/records/10113468/files/cmmr2023_4a-3.pdf); [Cheung et al. 2019](https://pubmed.ncbi.nlm.nih.gov/31708393/)
- Las medidas de compresión dependen mucho de la codificación (MIDI, ABC…) y del compresor. — [McGettrick, arXiv:2407.12000](https://arxiv.org/html/2407.12000v1)

### Inferences
- **Diseño mínimo de la prueba**:
  1. Un observador fijo: IDyOM, o un n-grama o Transformer pequeño entrenado con el corpus tonal del proyecto (75 lentos y 93 rápidos), *excluyendo* las obras de la prueba.
  2. Por obra, se calculan IC_t, H_t, la PIR_t (a 2–4 eventos vista), la sorpresa bayesiana sobre los parámetros con un modelo que se adapta dentro de la obra, el progreso de compresión acumulado, el plano H–C por voz y la TE entre el bajo y la melodía.
  3. La verdad de referencia, que no debe ser Claude porque el proyecto ya mostró que su juicio es circular: los pares del juez G1, la escala Bradley–Terry frente a obras reales del mismo carácter, los 9 pares de célebre frente a olvidada del mismo compositor y las escuchas del usuario.
  4. El criterio: que una medida *prediga* el orden de los pares mejor que el azar con un IC del 95 %, y que no se invierta frente al compositor menor (la trampa que ya conoce `evaluador.py`).
- **Aviso de potencia estadística**: con 9–20 pares, solo efectos grandes saldrán significativos. Hay que preregistrar qué medida y qué signo se esperan antes de mirar los datos (la teoría predice el signo: PIR/h_μ y progreso de compresión, positivos; IC de superficie, negativo frente al pastiche).
- **Riesgo conocido**: en el proyecto, `expectativa.py` y `memorabilidad.py` ya diagnostican el reaprovechamiento melódico, pero no predicen el enganche de célebres frente a controles. Eso hace pensar que las medidas de nivel nota son insuficientes, y refuerza las propuestas jerárquicas y de progreso (sección 8, puntos 1 y 3) frente a la IC media.

### Gaps
- No hay corpus público de partituras clásicas breves con juicios de calidad de oyentes en el que se haya comprobado ninguna de estas medidas, así que la prueba tendría que ser original.
