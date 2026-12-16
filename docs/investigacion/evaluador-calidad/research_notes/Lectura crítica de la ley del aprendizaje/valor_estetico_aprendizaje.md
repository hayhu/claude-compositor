# Valor estético y aprendizaje: lectura crítica (Brielmann y Dayan, Van de Cruys, Schmidhuber)

Notas de lectura adversaria para la hipótesis del proyecto: «la calidad de una obra crece con lo que el oyente
aprende de ella mientras la escucha (sorpresa bayesiana sobre parámetros, sumada, con más peso en frase y
sección)». Fecha: 16-12-2026.

## Qué se leyó y cómo

| Trabajo | Lectura |
|---|---|
| Brielmann y Dayan, «A computational model of aesthetic value», preprint PsyArXiv v2.0 (agosto de 2021; DOI de la versión publicada 10.1037/rev0000337, *Psychological Review* 129(6), 1319–1337, 2022) | **Texto completo** del preprint v2.0 (37 págs.). De la versión publicada, solo el resumen (coincide con el del preprint). No he comparado ecuación por ecuación con la versión de la revista. |
| Brielmann, Berentelg y Dayan, «Modelling individual aesthetic judgements over time», *Phil. Trans. R. Soc. B* 379: 20220414 (2024) | **Texto completo** (PMC10725758), sin el material suplementario. |
| Tieo et al., «Comparing activation typicality and sparsity in a deep CNN to predict facial beauty», *Computational Brain & Behavior* 8(2) (2024) | Solo los pasajes que citan a Brielmann y Dayan, y el resumen. |
| Van de Cruys, Bervoets y Moors, «Preferences need inferences: learning, valuation, and curiosity in aesthetic experience», preprint de capítulo del *Routledge International Handbook of Neuroaesthetics* (5-11-2021) | Secciones 1–7.2 enteras, que son el núcleo teórico y la revisión de pruebas; el final del capítulo (7.2 en adelante) solo en parte. |
| Van de Cruys, Damiano, Boddez, Król, Goetschalckx y Wagemans, «Visual affects: Linking curiosity, Aha-Erlebnis, and memory through information gain», *Cognition* 212: 104698 (2021) | **Solo el resumen** y fichas bibliográficas. |
| Voodla, Uusberg y Desender, «Affective valence does not reflect progress prediction errors in perceptual decisions», *Cogn. Affect. Behav. Neurosci.* 24: 60–71 (2024) | **Texto completo**: introducción, resultados y parte de la discusión. |
| Blain y Rutledge, «Momentary subjective well-being depends on learning and not reward», *eLife* 9: e57977 (2020) | Solo el resumen y la reseña de los revisores. |
| Herrmann y Schmidhuber, «Interestingness as an inductive heuristic for future compression progress», arXiv:2605.14831 (14-5-2026); versión ICML 2026 «Position: Interestingness is an inductive heuristic for future compression progress» (PMLR 306) | **Texto completo** de arXiv (33 págs.): secciones 1–2 y conclusiones leídas de corrido, y el resto revisado por búsqueda de términos. |
| Schmidhuber, «Formal theory of creativity, fun, and intrinsic motivation (1990–2010)», *IEEE TAMD* 2(3), 2010 | **Texto completo** (18 págs.). |
| Schmidhuber, «Driven by compression progress…», arXiv:0812.4360v2 (2009) | Secciones 2.3–2.13 y la de pruebas futuras, enteras; el resto, por búsqueda. |
| Ten, Kaushik, Oudeyer y Gottlieb, «Humans monitor learning progress in curiosity-driven exploration», *Nat. Commun.* 12: 5972 (2021) | **Texto completo** (PMC8514490), sin los métodos suplementarios. |
| Poli et al. 2020 (*Sci. Adv.*), Gold et al. 2019 (*J. Neurosci.*), Kathios et al. 2024 (*Psychol. Sci.*) | Solo el resumen o una ficha secundaria. |

Fórmulas y citas, del texto leído. Las derivaciones marcadas «(derivación propia)» son mías y están comprobadas
numéricamente; no están en los artículos.

---

## 1. Brielmann y Dayan (2022): el modelo

### Fórmula exacta (preprint v2.0, ecs. 1–7)

- Estímulo: vector de rasgos **s(t)**. Estado del sistema: gaussiana **X(t) = {μ(t), Σ}**; solo cambia la media.
- Recompensa sensorial inmediata (fluidez):
  **r(t) = log p(s(t); X(t)) = k − (s(t) − μ(t))ᵀ Σ⁻¹ (s(t) − μ(t)) / 2**  (ec. 1).
  Es exactamente **menos la sorpresa** (surprisal) del estímulo bajo el estado actual, más una constante.
- Valor del estado: **V(X(t); t) = K − KL(p_T(s; t) ‖ p(s; X(t)))**  (ec. 2). p_T es la «distribución verdadera
  esperada»: lo que el sujeto cree que verá **a largo plazo**. En las simulaciones es estacionaria.
- Aprendizaje: el estado se acerca al estímulo, **μ_j(t+1) = μ_j(t) + α (s_j(t) − μ_j(t))**, con 0 ≤ α < 1
  (ecs. 3–4). Es una regla delta con tasa fija; **no es inferencia bayesiana**: no hay distribución posterior sobre
  parámetros ni incertidumbre que se reduzca.
- Valor del aprendizaje: **ΔV(X(t); t) = V(X(t+1); t+1) − V(X(t); t)**  (ec. 5).
- Error de predicción temporal (TD): δ(t) = r(t) + ΔV (ec. 6). Valor estético:
  **A(t) = w₀ + w_r · r(t) + w_V · ΔV(X(t); t)**, con w_r, w_V ≥ 0 (ec. 7). Los pesos no suman una constante, y
  w_V se interpreta como el número (descontado) de estímulos futuros.

### Qué premia el término de aprendizaje (derivación propia)

Con covarianzas fijas, KL(p_T ‖ X) = cte + ½ (μ_T − μ)ᵀ Σ⁻¹ (μ_T − μ). Sustituyendo μ(t+1):

> **ΔV = α ⟨s − μ, μ_T − μ⟩_Σ − ½ α² ‖s − μ‖²_Σ = α ⟨s − μ, μ_T − μ⟩_Σ − KL(X(t+1) ‖ X(t))**

y por tanto

> **A = cte − (w_r + w_V α²) · ½‖s − μ‖²_Σ + w_V α ⟨s − μ, μ_T − μ⟩_Σ**

Consecuencias, todas en contra de la hipótesis tal como está formulada:

1. **La sorpresa nunca suma por sí misma.** Entra con signo negativo en los dos términos: en r(t) y, multiplicada
   por α², en ΔV. El desplazamiento del modelo, que es lo más parecido a la «sorpresa bayesiana» que tiene este
   modelo, KL(X(t+1)‖X(t)), **se resta** del valor del aprendizaje.
2. **Lo único que da valor a lo nuevo es la dirección.** El término lineal premia un estímulo que se aparta del
   estado actual **hacia el ideal a largo plazo p_T**. Lo nuevo vale si acerca al sistema a lo típico esperado, no
   por ser nuevo. Los autores lo dicen así: el valor puede ser alto si el estímulo es nuevo o sorprendente para el
   estado del sistema, «but is accurately reflective of the expected long-term distribution» (Phil. Trans. B, §2d).
3. **Óptimo.** El estímulo de valor máximo es s* = μ + [w_V α / (w_r + w_V α²)] (μ_T − μ). Con w_r = 0, s* es el
   que lleva el estado **exactamente a μ_T** en un paso (desplazamiento de pico, como una caricatura del prototipo).
   El modelo describe el valor de **tipicidad o prototipo dinámico**, no de información.
4. **La suma telescópica.** Σ_t ΔV(t) = V(X(T)) − V(X(0)) con p_T fija. Sumado sobre una obra, el término de
   aprendizaje es solo el **cambio neto de distancia al ideal** entre el principio y el final, sea cual sea el
   camino. Una obra que se aleja y vuelve suma ~0 por aprendizaje; lo que se acumula es Σ r(t), la fluidez. La
   hipótesis «sumar lo aprendido a lo largo de la obra» no se puede derivar de este modelo.

### Repetición y novedad

- **Mera exposición** (ajuste a la curva meta-analítica de Montoya et al. 2017: pendiente b = 0,0017,
  c = −0,00003, máximo hacia 34 exposiciones). La U invertida sale **solo** si el estímulo cae entre el estado
  inicial y p_T: al repetirlo, r sube, y ΔV primero sube y luego se hace negativo, porque el sistema se
  **sobreespecializa** y se aleja de p_T. Aburrimiento: «We get bored when our increasing excellence at
  processing the current object can no longer compensate for our consequent decreasing competence at processing
  other objects we expect to encounter in the future». Para ellos, el aburrimiento es un coste de
  sobreajuste, no la falta de algo que aprender.
- Con ajustes distintos de la geometría (estímulo, X(0), p_T), el mismo modelo reproduce subidas hasta una
  asíntota, curvas en U y curvas decrecientes (fig. 2 B–D). **Casi cualquier forma cabe**: cada patrón tiene su
  geometría, y la teoría apenas restringe.
- Con lesiones (w_r = 0, w_V = 0 o w_r = w_V = 1), ninguna variante reproduce la U invertida (fig. 3). En los
  ajustes, w_V era «consistently much larger» que w_r.
- Tinio y Leder (2009): el mejor ajuste pone **w_r = 0**, y μ de p_T **más complejo y más simétrico** que la
  categoría más compleja y simétrica. Son 14 parámetros libres para 36 medias (RMSE 0,191 en una escala de 1 a 6).
- **Repetición voluntaria (la canción favorita):** los autores reconocen que es «incompatible with a learning
  account unless one assumes that the observer will learn something new from every encounter». Su modelo la
  explica por r (fluidez), no por el aprendizaje. Es un argumento directo contra «calidad = lo que se aprende».
- La lista de objeciones a las teorías del aprendizaje que ellos mismos dan: juicios estéticos fiables en menos
  de 1 s (Belfi et al. 2018); el placer estable entre 1 y 30 s (Brielmann et al. 2017), cuando el aprendizaje
  predeciría que cambia; la repetición de lo favorito; y la confusión entre interés y placer, que la gente
  distingue en sus informes (Schindler et al. 2017), con Schmidhuber como ejemplo de esa confusión.

### Qué dicen de la música

- Ejemplo de fluidez: «the better the next tone in a sequence can be predicted based on the preceding tone(s), the
  easier it is to process, and so the greater the fluency». Aquí la predictibilidad **suma**.
- Citan a Cheung et al. 2019 (acordes sorprendentes agradables solo con incertidumbre baja), Witek et al. 2014
  (síncopa en U invertida) y Shany et al. 2019 (la sorpresa puede subir o bajar el placer según la pieza), y
  concluyen que la relación entre predicciones, su violación, la actualización y el juicio estético en música
  «remains to be explicitly examined».
- IDyOM se presenta como ejemplo musical de la idea de procesar bien los estímulos futuros. **El modelo no se ha
  probado con música**: no he encontrado ninguna prueba hasta diciembre de 2026, y la nota 1 del artículo de 2024
  solo dice que los estímulos dinámicos «should also be within the scope of the account».

### Limitaciones que declaran

KL elegida porque «exactly captures the average fluency», pero supone que X y p_T se quedan fijos («likely
incorrect»); modelos unimodales; p_T estacionaria; espacio de rasgos arbitrario.

## 2. Pruebas empíricas posteriores (2023–2026)

### La única prueba directa: Brielmann, Berentelg y Dayan (Phil. Trans. B, 2024)

- 100 personas de MTurk, **59 analizadas**; 55 imágenes de perros (7 fuente y 48 *morphs*, Neural Crossbreed),
  cada una valorada **una vez**; rasgos de VGG-16 reducidos por PCA a 2 o 3 dimensiones; validación cruzada de 16
  pliegues, con un ajuste individual por participante.
- RMSE mediano (test): media sin el sujeto 0,20; sin aprendizaje 2D 0,19 y 3D 0,17; **completo 2D 0,17 y 3D 0,15**.
- Comparaciones (Hedges g): **sin aprendizaje frente a completo: 0,381 (2D) y 0,222 (3D)**, efectos pequeños.
  ANOVA de medidas repetidas: F(4,232) = 47,0, η² = 0,45, pero ese η² mezcla todos los modelos, incluida la media
  sin el sujeto.
- Por participante: **solo 9 de 59** muestran diferencias significativas entre modelos.
- Correlación entre los RMSE de dos modelos cualesquiera: r ≥ 0,95. Los autores lo admiten: «the differences
  between models were small and the correlation between the models' performances high».
- Prueba del orden: barajan el orden de los ensayos 100 veces y reajustan. El orden real explica de media un
  **17 % más de varianza** (p = 2,07·10⁻⁵). Esta prueba tiene dos debilidades:
  (a) los ajustes barajados se hicieron **sin validación cruzada**, mientras que los parámetros del orden real
  salían de la selección por validación cruzada: la comparación no es simétrica;
  (b) cualquier efecto de secuencia (asimilación o contraste, deriva, cansancio) favorece al modelo con memoria.
  Lo que muestra es que **el orden importa y el modelo lo capta en parte**, no que la cantidad que se mide sea ΔV.
  Los autores reconocen que no compararon con los modelos de asimilación y contraste.
- r mediana = 0,65 por participante, en un conjunto de estímulos muy homogéneo. Los autores advierten que el
  componente de aprendizaje «might not be as evident when using a more heterogeneous stimulus set».
- Lo que **no** se prueba: ni la repetición (cada imagen una vez en el bloque analizado; el segundo bloque se
  reservó), ni la novedad frente a la tipicidad por separado, ni la música, ni obras de arte.

### Lectura de terceros

Tieo et al. (2024, *Computational Brain & Behavior*) resumen que, en ese test, «the value of learning only
moderately contributes to model performance» frente a la recompensa inmediata, y lo leen como primacía de la
fluidez. En caras, la «tipicidad estadística» explica un 8–11 % de la varianza del atractivo, y la escasez
(*sparsity*) de activaciones un 23–27 %.

### Veredicto sobre el término de aprendizaje

**Confirmado débilmente** y en un solo estudio, con imágenes homogéneas: efectos pequeños (g de 0,22 a 0,38),
significativos en 9 de 59 personas, y una prueba del orden asimétrica. No hay replicación independiente, ni prueba
con música, ni prueba de la repetición. No he encontrado estudios de 2025–2026 que lo prueben (Google Scholar no
estaba disponible; he buscado en la web por autores, títulos y términos).

## 3. Van de Cruys: el afecto como velocidad de reducción del error

### La teoría

- El capítulo del Handbook (Van de Cruys, Bervoets y Moors): «positive affect is determined by the rate of
  prediction error minimization, a change in uncertainty over time, and not by the momentary absence of
  prediction errors». La curiosidad es la expectativa de esa velocidad; el placer, alcanzarla. El «ajá» es una
  reducción **más rápida de lo esperado**, y se apoya en Dubey et al. 2021.
- Con la repetición, el capítulo predice que la obra pierde fuerza: «frequent engagement with a piece of art or
  music can detract from its emotionality […] we are often chasing an experience we cannot fully relive». La
  única salvedad son las expectativas sobreaprendidas: las caras cubistas siguen dando error.
- La familiaridad agradable se explica aparte, como el «warm glow of familiarity», que satisface predicciones
  viscerales. Es decir, el marco necesita **dos mecanismos**: velocidad de aprendizaje y conformidad con priors
  muy precisos, que se parece a la p_T de Brielmann y Dayan.
- La dirección importa: el cambio hacia más incertidumbre desagrada salvo que se transforme en estructura nueva.
- **Las pruebas, según los propios autores**: «If we turn to the direct evidence for this view, we must conclude it
  is scarce so far». Como apoyo citan Blain y Rutledge 2020 (el bienestar momentáneo sigue a los errores de
  probabilidad, es decir al aprendizaje, no a los de recompensa, en una tarea de bandido con n = 75), la
  recompensa de la información (Bromberg-Martin, Monosov), el ajá ligado a la memoria, y en música Cheung 2019 y
  Gold 2019, que solo son compatibles con la teoría.
- No encuentro ningún artículo titulado «Visceral surprise»: el título no existe con ese nombre. Lo más cercano de
  Van de Cruys, Damiano y Boddez es **«Visual affects» (Cognition 2021)**: con imágenes Mooney, la curiosidad y,
  sobre todo, la intensidad del ajá se asocian a la ganancia de información semántica, y el efecto de la curiosidad
  en la memoria está mediado por el ajá. Mide **ganancia de información y ajá**, no agrado estético de una obra, ni
  velocidad, ni repetición. Lo he leído solo en resumen.

### Prueba empírica directa y en contra: Voodla, Uusberg y Desender (2024)

- Es una tarea de puntos en movimiento con dificultad real y esperada manipuladas por separado; 67 personas
  recogidas y **39 analizadas**. Ponen a prueba la versión de Van de Cruys (2017): afecto = velocidad real menos
  velocidad esperada de minimización del error.
- Resultado: dificultad real F(1,38) = 44,07; dificultad esperada F(1,38) = 16,30; **interacción F = 0,07,
  p = 0,79**. El afecto es máximo cuando se espera fácil y **es** fácil, y no cuando se espera difícil y resulta
  fácil, como pediría el error de predicción. Esperar progreso y tenerlo **suman**. Su conclusión: el afecto es
  sensible al progreso esperado y real, «it does not reflect the computation of a progress prediction error».
- Límites: el «progreso» es acumulación de evidencia dentro de un ensayo, no aprendizaje de un modelo; muestra
  pequeña; afecto en una escala de 6 puntos. Aun así, es la única prueba directa que conozco de la versión de
  «error de velocidad», y **no la sostiene**.

## 4. Herrmann y Schmidhuber (2026): existe y no trata de música

- **Existe**: arXiv:2605.14831, enviado el 14-5-2026, cs.AI con cs.LG, «Interestingness as an Inductive Heuristic for
  Future Compression Progress», de Vincent Herrmann y Jürgen Schmidhuber (IDSIA y KAUST). Versión de ICML 2026 como
  *position paper* (PMLR 306, págs. 170512–170543) con el título «Position: Interestingness is…».
- Contenido: el interés como heurística **prospectiva** de progreso de compresión futuro, formalizada con
  complejidad de Kolmogorov y estadística algorítmica, con perfiles de complejidad y tiempo bajo tres priors
  (Length, Algorithmic, Speed). Resultados: el progreso esperado cae de forma **exponencial** con el tiempo desde la
  última ruptura, y el prior algorítmico es más optimista que el de longitud, con una ganancia esperada
  cuadrática. Los experimentos usan 2-Tag systems, Rule 110 y Brainfuck.
- **No trata de música, ni de humanos, ni de estética.** Las búsquedas de «music», «aesthetic» o «beauty» no dan
  nada en el cuerpo; solo aparece el título de Schmidhuber 2009 en la bibliografía.
- Lo relevante para la hipótesis:
  - Distinguen la ganancia de información o sorpresa bayesiana (Itti y Baldi) del progreso de compresión: «Not
    all information gain is necessarily compression progress, and information gain […] does not usually take
    the description length of the model itself into account».
  - Las medidas a posteriori (información ganada, progreso, compresión) les parecen insuficientes, porque lo que
    interesa es **lo que queda por aprender**.
  - En las conclusiones especulan con que los objetos de emergencia sin escala (Mandelbrot, el Juego de la vida,
    la biología), con muchas «caídas» de complejidad en muchos niveles, son los de interés duradero. Es una idea
    afín al «más peso en frase y sección» del proyecto, pero **no se pone a prueba**.

## 5. Schmidhuber (2009/2010): qué predice sobre repetición y ruido

- Definición: recompensa intrínseca r_int(t+1) = f[C(p(t), h(≤t+1)), C(p(t+1), h(≤t+1))], por ejemplo f(a,b) = a − b:
  la **mejora** del compresor sobre **toda la historia**, medida con los modelos viejo y nuevo sobre los mismos
  datos. En tiempo continuo, I(D, O(t)) ∼ ∂B(D, O(t))/∂t, donde B es la «belleza» o compresibilidad subjetiva.
  Distingue belleza, que es compresibilidad (estado), de interés, que es su derivada.
- **Ruido**: aburre. Los datos de una pantalla de ruido blanco son incompresibles y no dan progreso. Rechaza la
  sorpresa de Shannon: «Neither the arbitrary nor the fully predictable is truly novel or surprising».
- **Repetición**: aburre cuando ya se ha comprimido. La canción escuchada 20 veces seguidas «became too
  subjectively predictable». Predice que el interés **baja** al repetir, y no da cuenta del placer de volver a lo
  conocido; por eso Brielmann y Dayan le reprochan confundir interés con placer.
- **Sobre la sorpresa bayesiana**: es su propia variante de 1995 (KL entre prior y posterior; Itti y Baldi 2005 la
  llaman «formalmente idéntica»). La juzga «well-founded» solo si el modelo probabilístico capta todas las
  dependencias. Pero la llama «naive» porque no descubre regularidades algorítmicas (los dígitos de π parecen
  aleatorios a un aprendiz estadístico) y, frente al MDL, **no castiga modelos complejos que sobreajustan**.
- Música: la obra interesante es la que no es ni la oída diez veces ni la «weird one» con ritmo y tonalidad del
  todo ajenos. Explica la impopularidad de Schönberg por una estructura menos accesible. Todo es anecdótico.
- **Pruebas con humanos: ninguna en el artículo.** En 2009 propone experimentos («Is the reward indeed strongest
  when the predictions are improving most rapidly?») y cita a Itti y Baldi (atención visual) como confirmación
  parcial de la variante de 1995.
- Pruebas posteriores con humanos, en otros dominios:
  - **Ten et al. 2021** (*Nat. Commun.*, n = 382, tareas de categorización con una aleatoria): los modelos con
    **progreso de aprendizaje y porcentaje de aciertos** ajustan mejor la elección que cualquiera de los dos solo
    (AIC: 492 frente a 693 del azar; el mejor en el 71–74 % de los participantes). Quienes se guían por el
    progreso evitan la tarea aleatoria y aprenden más (dominan las tres tareas en un 64 % frente a un 35 %).
    Pero el grupo con meta externa dedicó **un 36,9 % del tiempo a la tarea aleatoria**, por encima del azar: la
    gente sí se deja atrapar por el ruido cuando busca error alto. Mide elección y exploración, **no placer**.
  - Poli et al. 2020 (bebés, *Sci. Adv.*; solo resumen): la mirada sigue la sorpresa, la predictibilidad y el
    progreso de un aprendiz ideal.
  - Blain y Rutledge 2020 (resumen): el bienestar momentáneo sigue al aprendizaje y no a la recompensa.
  - En estética y música no he encontrado ninguna prueba directa de «progreso de compresión → agrado». Gold et
    al. 2019 y Cheung et al. 2019 relacionan el placer con la sorpresa (IC) y la incertidumbre (entropía) con
    IDyOM, con una interacción de tipo zona óptima, y los autores lo interpretan como posible «reward for
    learning». Pero miden **sorpresa e incertidumbre por acorde o nota, no aprendizaje**. Kathios et al. 2024
    (escala de Bohlen-Pierce; resumen) atribuyen las nuevas preferencias a **minimizar el error de predicción**,
    que se acerca más a la fluidez que a la novedad.

## 6. Qué apoya y qué contradice la hipótesis del proyecto

**A favor (débil):**
- Varias escuelas (Schmidhuber, Van de Cruys, Brielmann y Dayan) ponen el aprendizaje en el centro del valor
  estético, y Brielmann y Dayan necesitan un término de aprendizaje para la U invertida de la mera exposición.
- Hay pruebas de que el orden y el aprendizaje modulan el agrado en imágenes (17 % de varianza; efecto pequeño) y
  de que el progreso de aprendizaje guía la exploración (Ten et al.).
- Herrmann y Schmidhuber dan una razón teórica para valorar los objetos con estructura en muchos niveles, cercana
  al «más peso en frase y sección».

**En contra (fuerte):**
1. **Definición incompatible.** En Brielmann y Dayan, «aprendizaje» es una regla delta de tasa fija, sin
   posterior, y su valor (ΔV) premia **acercarse a la distribución esperada a largo plazo**: tipicidad o ideal,
   no información. La parte del aprendizaje que se parece a la sorpresa bayesiana, KL(X(t+1)‖X(t)), **entra
   restando** (derivación propia, §1).
2. **La suma no tiene sentido en su modelo.** ΣΔV telescopia en V(final) − V(inicio): no hay acumulación de «lo
   aprendido» a lo largo de la obra.
3. **Schmidhuber rechaza la sorpresa bayesiana como medida suficiente**: es ingenua para regularidades algorítmicas
   y no castiga la complejidad del modelo. Herrmann y Schmidhuber 2026 lo repiten. En un modelo con muchos
   parámetros (tablas de Markov de orden alto, por ejemplo), una secuencia que varía todo actualiza muchos
   parámetros y suma mucha sorpresa bayesiana. Es el problema de la tele con ruido en versión suave, y encaja con
   el hallazgo del proyecto: el pastiche de LLM lo varía todo, y el maestro está en una banda (inferencia mía).
4. **Repetición.** Las tres teorías predicen que el valor por aprendizaje cae al repetir. La querencia por volver
   a lo conocido la explican por fluidez o priors, no por aprendizaje, y Brielmann y Dayan lo reconocen como
   objeción a las teorías del aprendizaje. Para música, donde la repetición estructural y la reescucha son
   centrales, esto pesa mucho.
5. **Pruebas escasas o en contra.** Van de Cruys admite que la evidencia directa es escasa. La única prueba directa
   de la versión de «velocidad» (Voodla et al. 2024) no la confirma: el afecto es aditivo, no un error de
   predicción. La prueba de Brielmann y Dayan tiene efectos pequeños y no toca música ni repetición. Nadie ha
   probado con humanos el progreso de compresión como causa de agrado estético.
6. **Interés frente a placer.** Los que estudian el valor estético en sentido estricto separan interés o
   curiosidad (lo que sigue al aprendizaje) de agrado o belleza (lo que sigue a la fluidez). La hipótesis del
   proyecto mide lo primero y lo llama calidad.

**Consecuencia práctica para el programa de falsación:** una prueba honesta debería enfrentar como mínimo (a) la
suma de sorpresa bayesiana; (b) la sorpresa con signo negativo más un término de tipicidad hacia un ideal de
corpus, al estilo de Brielmann y Dayan, donde p_T sería el corpus de maestros del mismo carácter; y (c) el
progreso de compresión con penalización MDL. El caso decisivo es el pastiche que lo varía todo: si (a) le da más
puntuación que al maestro, la hipótesis queda falsada en su forma actual.

## Fuentes

- Brielmann y Dayan, preprint PsyArXiv v2.0 (DOI 10.31234/osf.io/eaqkc); versión publicada,
  doi:10.1037/rev0000337.
- Brielmann, Berentelg y Dayan 2024, https://pmc.ncbi.nlm.nih.gov/articles/PMC10725758 (datos y código:
  https://github.com/aenneb/test-aesthetic-value-model).
- Tieo et al. 2024, https://pmc.ncbi.nlm.nih.gov/articles/PMC13298650/
- Van de Cruys, Bervoets y Moors, preprint del capítulo del Handbook, https://lirias.kuleuven.be/retrieve/666162
- Van de Cruys et al. 2021, *Cognition* 212: 104698 (solo resumen).
- Voodla, Uusberg y Desender 2024, doi:10.3758/s13415-023-01147-8.
- Blain y Rutledge 2020, https://elifesciences.org/articles/57977 (solo resumen).
- Herrmann y Schmidhuber 2026, https://arxiv.org/abs/2605.14831 y https://proceedings.mlr.press/v306/herrmann26a.html
- Schmidhuber 2010, https://people.idsia.ch/~juergen/ieeecreative.pdf ; Schmidhuber 2009, https://arxiv.org/abs/0812.4360
- Ten et al. 2021, https://pmc.ncbi.nlm.nih.gov/articles/PMC8514490/
- Gold et al. 2019, *J. Neurosci.* 39(47); Kathios et al. 2024, *Psychol. Sci.* 35(1); Poli et al. 2020, *Sci. Adv.*
  (solo resúmenes).
