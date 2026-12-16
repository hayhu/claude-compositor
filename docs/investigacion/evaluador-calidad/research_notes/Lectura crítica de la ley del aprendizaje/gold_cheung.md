# Gold 2019, Cheung 2019 y lo que vino después: lectura adversaria

Fecha: 16-12-2026. Lectura crítica para poner a prueba la hipótesis especulativa del proyecto: la calidad de una
obra crece con lo que el oyente **aprende** de ella al escucharla (sorpresa bayesiana sobre los parámetros del
modelo, sumada y con más peso en frase y sección), no con la sorpresa en sí.

## Fuentes y nivel de lectura

| Artículo | Qué leí | Dónde |
|---|---|---|
| Gold, Pearce, Mas-Herrero, Dagher y Zatorre (2019), *J. Neurosci.* 39(47): 9397–9409 | **Texto completo** (HTML de PMC6867811): métodos, tablas 1 y 2, resultados, pies de figura y discusión. No vi las figuras como imagen. | pmc.ncbi.nlm.nih.gov/articles/PMC6867811 |
| Cheung, Harrison, Meyer, Pearce, Haynes y Koelsch (2019), *Curr. Biol.* 29: 4084–4092 | **Texto completo** (PDF publicado, 14 págs., con los STAR Methods; signos menos recuperados del PDF; figuras 1 y 2 vistas como imagen). **No** leí el material suplementario (tablas S1–S4, figuras S1–S3). | stefan-koelsch.de (PDF del autor) |
| Gold, Pearce, McIntosh, Chang, Dagher y Zatorre (2023), *Front. Neurosci.* 17: 1209398 | **Texto completo** (PDF). Sin el suplemento. | frontiersin.org |
| Cheung, Harrison, Koelsch, Pearce, Friederici y Meyer (2024), *Phil. Trans. R. Soc. B* 379: 20220420 | **Texto completo** (PMC10725761). | PMC |
| Mas-Herrero y Marco-Pallarés (2025), *PNAS* 122: e2500494122, «Predictive processes shape individual musical preferences» | **Texto completo** (PMC12304940). | PMC |
| Belfi (2025), comentario en *PNAS* 122(33): e2516635122 | Texto completo (PMC12377756). | PMC |
| Kathios, Sachs, Zhang, Ou y Loui (2024), *Psychol. Sci.* 35(1): 34–54 | Resumen, resultados de los estudios 1–8 y discusión (manuscrito aceptado, PMC13371869). | PMC |
| Marion, Gao, Gold, Di Liberto y Shamma (2024), IDyOMpy, *J. Neurosci. Methods* | Sección 3.4 (reanálisis de los datos de Gold 2019). | par.nsf.gov |
| Ueno y Shimada (2024), *Brain Sci.* 14(11): 1130 | **Solo un resumen automático** de la página completa (WebFetch); cifras sin verificar a mano. | PMC11592396 |

Cuando una cifra viene de un resumen o es cálculo mío, lo digo.

---

## 1. Gold et al. (2019), «Predictability and uncertainty in the pleasure of music: a reward for learning?»

### Diseño exacto
- **Estímulos:** 55 fragmentos de música real tomados de bases MIDI públicas (Table 1), más 2 de práctica y 9 de
  atención. **Monofónicos** (una sola nota a la vez: piezas solistas o la línea melódica de una obra polifónica),
  **30 ± 2 s**, tempo forzado a 96, 120 o 144 lpm, sintetizados con **flauta** (Kontakt 5) y humanizados con un
  25 % de desplazamiento aleatorio de ataques. No son grabaciones: son MIDI renderizados.
- **Gama de estilos:** folk irlandés, chino y japonés, estudios de flauta (Andersen, Koehler, Gariboldi), Bach,
  Telemann, Mozart, Vivaldi, Fauré, Chopin, Debussy (*Syrinx*), Berg, Marais, Couperin y, en el extremo de más
  sorpresa, **improvisaciones de jazz** (Hancock, Gillespie, Ellington, Corea, Schwartz, Jaspar) y una pieza
  **atonal** (Fukushima, *Mei*, mDW-IC = 16,52, la más alta). Los fragmentos más sorprendentes son, en gran parte,
  jazz, atonal o impresionista, tocados por un sintetizador de flauta sin armonía.
- **Participantes:** estudio 1, 44 reclutados y 43 analizados (25 mujeres; 21,6 ± 3,3 años). Se **excluyó a
  quien listaba jazz o música atonal entre sus cinco géneros favoritos** (3 personas), porque el modelo está
  entrenado con música tonal folk y clásica. Sofisticación musical media en torno al percentil 30. Estudio 2,
  27 personas (8,1 ± 6,4 años de formación; 12 músicos en activo).
- **Variable dependiente:** estudio 1, **agrado tras cada fragmento**, Likert 1–7 (por pieza, no momento a
  momento). Se excluyeron los ensayos reconocidos como familiares (431 de 2337, el 18,4 %); los fragmentos más
  predecibles se reconocían más (r = −0,28, p = 0,04), así que la exclusión quita sobre todo predecibles
  familiares. Estudio 2: **valoración continua** con teclas 1–4 durante la escucha, promediada por fragmento;
  12 fragmentos, cada uno **7 veces seguidas**.

### Cómo se midieron sorpresa e incertidumbre
- **IDyOM** con **memoria larga (LTM) y corta (STM)** combinadas (media geométrica ponderada por la entropía).
  La STM aprende dentro de cada fragmento.
- LTM entrenada con **903 melodías**: 152 canciones folk canadienses, 566 alemanas (Essen) y 185 corales de Bach.
- Se probaron 7 configuraciones de puntos de vista (ioi-ratio con cpitch, cpint o cpintfref; enlazados o no) y
  versiones ponderadas por la duración. Ganó **ioi-ratio y cpitch sin enlazar**, con la IC media **ponderada por
  la duración** (mDW-IC). Se eligió comparándola con las valoraciones de *inesperado* de una muestra aparte de
  24 personas: **R² = 0,13** (Table 2). Es la validación del modelo: explica el 13 % de lo que la gente llama
  inesperado.
- Cada fragmento se resume en **un número**: la media de IC y la media de entropía (mDW-Ent) de todas sus notas.
  La correlación entre ambas es **r = 0,44** (p < 0,001). Según la Table 2, la entropía media **no** se asoció
  con lo inesperado en la configuración elegida (p = 0,109).

### Resultados con sus tamaños (texto completo)
- **Estudio 1, IC:** el modelo óptimo tiene término lineal negativo (β = −0,21) y cuadrático negativo
  (β = −0,09). R² = **26,3 %**. El modelo solo lineal explica el **25,3 %** y el solo cuadrático, el 26,0 %. Es
  decir, **la curvatura (el «Wundt») añade 1 punto de varianza**; el resto es pendiente negativa más variación
  entre personas. (Los R² parecen incluir los efectos aleatorios por sujeto; el artículo no separa el R²
  marginal del condicional.)
- **Estudio 1, entropía:** lineal β = −0,09 y cuadrático β = −0,06; R² = **19,1 %**, frente a 19,1 % y 19,0 % de
  las alternativas: la curvatura **no añade casi nada** a la varianza explicada, aunque el test de razón de
  verosimilitudes sea significativo.
- **Interacción IC × entropía (estudio 1):** no se ajustó en el modelo mixto. Se agruparon los 55 estímulos en
  6 grupos por k-medias (6, 17, 13, 8, 7 y 4 estímulos: muy desequilibrados) y se hizo un ANOVA de medidas
  repetidas: interacción **F = 3,17, η²p = 0,07, p = 0,06** (**no significativa**). Comparaciones planeadas:
  - con **entropía baja**, lo muy sorprendente gusta menos que lo poco y lo medio (p < 0,001), y **poca sorpresa
    y sorpresa media no difieren (p = 0,35)**;
  - con **entropía alta**, la poca sorpresa gusta más que la media (p = 0,01).
  - Es decir, **en ningún contexto la sorpresa media o alta gusta más que la baja.** La lectura «se prefiere más
    sorpresa cuando la incertidumbre es baja» **no está en los datos de 2019**: lo que hay es que con entropía
    baja la curva es plana entre sorpresa baja y media.
- **Estudio 2:** IC solo cuadrático (β = −0,18), R² = **41,6 %** con pendientes aleatorias; el lineal no mejora
  (p = 0,30). Entropía, lineal −0,31 y cuadrático −0,25, R² = 34,9 %. **No se probó la interacción IC × entropía**
  («por el conjunto limitado de estímulos»).
- **Repetición:** el agrado **baja** de la 1.ª a la 7.ª escucha (efecto cuadrático negativo). El efecto Wundt de
  la IC **no cambia** con las repeticiones (interacción p = 0,38), y el modelo con repetición no mejora al que no
  la tiene (p = 0,18).
- **Diferencias individuales:** R² individual de 0,005 a 0,42 (media 0,12) en el estudio 1, y de 0,001 a 0,54
  (media 0,24) en el 2; **31 de 43** y **23 de 27** personas tienen cuadrático negativo. Más sofisticación
  perceptiva, preferencias más agudas y más inclinadas hacia **menos** sorpresa (R² = 0,10–0,15; curtosis y
  asimetría correlan 0,94, así que son casi la misma medida).

### Qué dicen del «aprendizaje»
- El título lleva signo de interrogación, y con razón: **no miden aprendizaje**. Ni curvas de aprendizaje, ni
  memoria posterior, ni cambio en las predicciones del oyente. La relación con el aprendizaje está en la
  discusión, como marco: reducir incertidumbre (entropía alta con IC baja) y buscar información (IC media con
  entropía baja) serían componentes del aprendizaje y tendrían valor de recompensa (Oudeyer, Kidd, Gottlieb…).
  Proponen que las sorpresas generen errores de predicción de recompensa positivos cuando ayudan a construir el
  modelo, y predicen que el núcleo accumbens respondería más a la complejidad intermedia. Todo eso es
  **especulación declarada**.
- Su propio dato no apoya la mitad de «buscar información»: con entropía baja, la IC media **no** gusta más que la
  baja (p = 0,35).

### Limitaciones que reconocen
- Faltan estímulos muy simples (escalas, notas repetidas): el lado ascendente de la U está poco muestreado.
- La muestra es poco sofisticada (percentil 32); con oyentes expertos o más gama el efecto podría cambiar.
- IC y entropía correlacionan; hay que separarlas mejor.
- El descenso con la repetición lo atribuyen al aburrimiento, no a un cambio de la preferencia por la
  complejidad.

### Limitaciones que no reconocen (lectura mía)
1. **Confusión de complejidad con género y familiaridad de estilo.** La IC alta la ponen sobre todo el jazz, lo
   atonal y el impresionismo, juzgados por un IDyOM entrenado con folk y corales, y por oyentes **filtrados para
   que no fueran aficionados al jazz ni a lo atonal**. «Lo muy sorprendente gusta menos» puede ser «a quien no le
   gusta el jazz no le gusta el jazz en flauta MIDI». Mas-Herrero 2025 encuentra precisamente que a quien le gusta
   el jazz le va un punto óptimo más alto.
2. **El Wundt es casi todo pendiente.** La curvatura añade 1 punto de R² en la IC y 0,1 en la entropía (estudio 1).
3. **La interacción no es significativa** (p = 0,06) y sale de celdas de 4 a 17 estímulos.
4. **La misma IDyOM para un fragmento escuchado 7 veces.** La STM se reinicia en cada escucha, pero el oyente no:
   en la 7.ª vez casi nada es sorprendente para él. Que el efecto Wundt **no cambie** con la repetición indica que
   el agrado sigue a una propiedad estable del estímulo (su estilo, su distancia al corpus) y no a lo que se está
   aprendiendo en ese momento.
5. **Validación débil de la IC:** el R² de 0,13 con lo inesperado subjetivo.
6. **Dato curioso (inferencia mía, no confirmada):** la «muestra independiente» de 24 personas que eligió la
   configuración de IDyOM (17 mujeres, 22,08 ± 2,70 años, 2,89 ± 4,52 años de experiencia musical) tiene
   **exactamente** la misma demografía que los 24 participantes de fMRI de Gold 2023. Si son las mismas
   personas, la configuración del modelo se ajustó con los participantes del estudio posterior.

### ¿Se replicó?
- **Gold 2023** (mismo laboratorio, mismos estímulos): **no** replica el Wundt de la IC; el efecto es **lineal
  negativo** (abajo).
- **IDyOMpy (Marion et al., 2024, con Gold como coautor)** reanalizó los datos de este estudio: la entropía da un
  Wundt con R² ≈ 0,19–0,20, pero para la IC **una regresión lineal explicó más varianza que la cuadrática**, y
  dejaron fuera ese análisis.
- **Mas-Herrero y Marco-Pallarés (2025)** sí encuentran una U invertida para la IC, desplazada hacia lo
  predecible, pero con la **interacción al revés** (abajo).

---

## 2. Cheung et al. (2019), «Uncertainty and surprise jointly predict musical pleasure…»

### Diseño exacto
- **Estímulos:** 30 progresiones de acordes del McGill Billboard (canciones del Hot 100 de 1958 a 1991),
  **1039 acordes** en total, de 30 a 38 acordes por progresión (media 34,6). **Solo los acordes**: sin melodía,
  sin ritmo ni letra, **transportados a do mayor**, **isócronos, 2,4 s por acorde**, timbre sintético (guitarra de
  jazz, guitarra acústica y marimba tocando todos el acorde completo) y uno de tres ritmos de batería en 4/4
  (contrabalanceado). Unos 83 s por progresión.
- **Selección de estímulos:** de 494 807 subsecuencias posibles se exigió empezar en la tónica en estado
  fundamental, acabar en cadencia perfecta o plagal, tener **al menos un acorde de cada cuadrante**
  (IC alta o baja × entropía alta o baja, con cortes del 40 % del corpus) lejos de los bordes, varianza
  suficiente y repeticiones limitadas. La última criba (Kendall entre IC y entropía del acorde siguiente) se hizo
  «para otro estudio». En el conjunto final, la IC y la entropía **no correlacionan** (r = −0,02).
- **Participantes:** experimento 1 (conducta), **n = 39** (21 mujeres; 24,1 años; sofisticación en el percentil 31;
  formación entre los percentiles 1 y 86). Experimento 2 (fMRI), **n = 40**, gente distinta.
- **Variable dependiente:** **agrado momentáneo por acorde**, con un deslizador mecánico continuo (muestreo a
  20 Hz, filtro de mediana y la **moda** entre 1 s después del inicio del acorde y su final; el primer acorde se
  descarta porque cada ensayo empieza con el deslizador al mínimo). **La variable modelada es la media entre
  sujetos de cada acorde**: 1039 observaciones, no 39 × 1039. No hay efectos aleatorios por sujeto (se quitaron
  porque los residuos se volvían muy heterocedásticos).
- **Modelo:** mixto lineal (glmmTMB) con estructura AR(1) entre acordes sucesivos, efectos aleatorios por
  estímulo y covariables: **disonancia sensorial, centroide espectral, complejidad espectral** (Essentia) y, ojo,
  el **agrado global y la activación de la secuencia**, valorados por los mismos sujetos al final de cada una.
  Todo estandarizado.

### Cómo se midieron sorpresa e incertidumbre
- IDyOM de **un solo punto de vista**: el alfabeto son los símbolos de acorde del corpus (grado, tipo e
  inversión), sin vistas derivadas. LTM entrenada con el McGill Billboard con **validación cruzada de 10
  particiones** (los estímulos no están en su propio entrenamiento); configuración «BOTH» (LTM + STM, la STM
  aprende la canción en curso). Orden máximo 10 en la LTM y sin límite en la STM (según Cheung 2024).
- Sorpresa = IC del acorde; incertidumbre = entropía antes de oírlo.

### Resultados con sus tamaños (texto completo; signos verificados en el PDF)
Table 1 (β estandarizados con IC 95 % de Wald):

| Predictor | β | IC 95 % | p |
|---|---|---|---|
| Incertidumbre | **−0,143** | [−0,186, −0,099] | 2,3·10⁻¹⁰ |
| Sorpresa | **−0,327** | [−0,418, −0,236] | 6,6·10⁻⁸ |
| Incertidumbre × sorpresa | **−0,124** | [−0,183, −0,064] | 0,00025 |
| Disonancia sensorial | −0,251 | | 1,4·10⁻⁵ |
| Complejidad espectral | +0,224 | | 1,7·10⁻⁶ |
| Centroide espectral | +0,072 | | 0,003 |
| Agrado global de la secuencia | +0,171 | | 0,02 |

R² marginal = **0,476** y condicional = 0,654, pero ese R² incluye las covariables acústicas y el agrado global
de la secuencia: **no es la varianza que explican la sorpresa y la incertidumbre.**

**La forma real de la interacción (cálculo mío con la Table 1).** Con variables tipificadas, la pendiente de la
sorpresa es −0,327 − 0,124·U. Solo es positiva si la incertidumbre está **más de 2,64 desviaciones típicas por
debajo de la media**. La pendiente de la incertidumbre (−0,143 − 0,124·S) solo es positiva si la sorpresa está
más de 1,15 DT por debajo de la media. El punto de silla está en (U ≈ −2,6; S ≈ −1,2). Así pues:
- en casi todo el rango, **más sorpresa = menos agrado**, y la caída es **más fuerte cuanto más incierto** es el
  contexto: con la incertidumbre en +1,5 DT, el efecto de la sorpresa dobla al de la disonancia;
- la frase del resumen («acordes que se desvían mucho de lo esperado, con poca incertidumbre, dan mucho placer»)
  depende de la esquina U < −2,6 DT del **mapa de contorno (figura 2B), que se extiende a ±4 DT**. La figura 1C
  muestra la entropía de los estímulos entre 0 y unos 8 bits; no tengo la media ni la DT, pero −2,6 DT está, como
  mucho, en el extremo de los datos. **El «placer de la sorpresa en contexto seguro» es en buena parte una
  extrapolación de un modelo lineal con producto.** Los autores no lo dicen. Mas-Herrero 2025 lo señala para los
  dos estudios: las preferencias «raras» caen en los cuadrantes peor muestreados.

**fMRI (experimento 2):** la interacción modula amígdala e hipocampo (izq. β = −0,116, p corregida = 0,045; der.
β = −0,140, p = 0,0018) y la corteza auditiva (izq. −0,182; der. −0,128). En el **núcleo accumbens y el caudado,
ni la sorpresa ni la interacción** (p corregidas > 0,99): solo un efecto **positivo de la incertidumbre** (NAcc
der. β = 0,242; caudado izq. 0,281; también el pre-SMA, 0,358). En el escáner la tarea era atender a cómo encajan
los acordes, **sin valorar el agrado**: el mapa cerebral se correlaciona con la IC y la entropía, no con el
placer medido en esas personas.

### Qué dicen del «aprendizaje»
- En 2019, nada medido. La discusión lo enmarca en el *predictive coding* y la energía libre: la música daría
  placer animando a generar y resolver expectativas, y el accumbens modularía la «saliencia de incentivo» (las
  ganas de información que resuelva la incertidumbre). Es interpretación.
- **En su artículo de 2024, los mismos autores lo dicen sin rodeos** al hablar de la hipótesis del progreso del
  aprendizaje: «While plausible, empirical evidence remains to be demonstrated» (Cheung et al., 2024).

### Limitaciones que reconocen
Estímulos isócronos y sintéticos sin melodía ni ritmo; valores de IC y entropía relativos al corpus Billboard; la
generalización a otros estilos y el papel de la enculturación quedan abiertos.

### Limitaciones que no reconocen (lectura mía)
1. **El signo de la sorpresa es negativo en casi todo el espacio de los datos** (arriba); el titular depende de
   una esquina extrapolada.
2. **Agregación:** se modela la media de 39 oyentes por acorde; no se sabe cuántos individuos muestran la silla.
3. **Covariable circular:** el agrado global de la secuencia sale de las mismas personas que dan el agrado por
   acorde.
4. **Posible artefacto de posición (hipótesis mía, sin verificar):** cada ensayo empieza con el deslizador en el
   mínimo, y al principio de una progresión la entropía de IDyOM es máxima (figura 1A: unos 8 bits en los
   primeros acordes). La subida inicial del deslizador coincide con la incertidumbre alta. El modelo no incluye la
   posición del acorde.
5. **Es armonía sin música:** 2,4 s por acorde, isócrono, en do mayor y con un ritmo de batería que no es el de
   la canción.
6. **La fMRI no es de placer:** relaciona la BOLD con IC × entropía en otras personas que no valoraban el agrado.

### ¿Se replicó?
- **Cheung et al. 2024** reanaliza **los mismos datos del experimento 1** (mismos 39 sujetos y estímulos) con
  modelos bayesianos: IC −0,319, entropía −0,139 e interacción −0,118, más la disimilitud tonal sensorial (PP),
  que **sube** el agrado (+0,184) con un efecto aditivo e independiente. **No es una réplica independiente.**
  Añade dos datos útiles: la IC de los estímulos está muy sesgada (casi todos los acordes tienen IC baja, con
  pocos picos) y la IC explica más del doble que el modelo sensorial en la sorpresa que se juzga.
- **Gold 2023** dice que Cheung «replicó» a Gold 2019, pero ni las medidas (acorde frente a pieza) ni la forma
  coinciden (abajo).
- **Mas-Herrero 2025** encuentra la interacción **en sentido contrario**.
- No encontré ninguna réplica directa, preregistrada e independiente de ninguno de los dos.

---

## 3. Gold et al. (2023), «Auditory and reward structures reflect the pleasure of musical expectancies during naturalistic listening»

- **Estímulos:** **50 de los mismos fragmentos** de Gold 2019 (30 s, monofónicos, flauta MIDI). Misma IDyOM,
  mismas medidas por fragmento (mDW-IC y mDW-Ent). Lo de «naturalista» se refiere a escuchar fragmentos reales,
  no a música grabada.
- **Participantes:** **24** (17 mujeres, 22,08 ± 2,70 años; 9 con formación musical y 2 en activo; percentil 33 de
  sofisticación), cribados otra vez para excluir aficionados al jazz y a lo atonal. **Dentro del escáner.**
- **Variable dependiente:** agrado continuo con un joystick (−150 a 150), **promediado por fragmento** para los
  análisis. La serie momento a momento no se analiza («difícil de interpretar»).
- **Resultados de conducta:**
  - **Sorpresa: solo efecto lineal negativo** (β = −12,30, p < 0,001; R² = 46,2 %); el cuadrático no es
    significativo (β = −0,70, p = 0,22). **El Wundt de la IC de 2019 no se replica.** Los autores lo
    justifican con el ruido del escáner, que empujaría hacia lo predecible, y con que en 2019 ya había pendiente
    negativa.
  - Entropía: U invertida (lineal −9,30, cuadrático −3,71; R² = 38,4 %).
  - **Interacción:** un modelo con términos lineales y cuadráticos de ambas y sus interacciones explica el
    49,6 % (frente al 46,2 % del modelo de IC sola), con **silla**: gustan más los de **incertidumbre baja y
    sorpresa intermedia** o los de incertidumbre alta y sorpresa baja. **En el texto no se dan los coeficientes ni
    la p de los términos de interacción.** Con 4 categorías (figura 4C), los de **incertidumbre baja gustan igual
    tengan la sorpresa que tengan**, y solo cae el cuadrante incertidumbre alta y sorpresa alta. Los propios
    autores admiten que en sus datos el agrado **baja con la sorpresa más alta incluso con incertidumbre baja**.
  - IC y entropía correlacionan **r = 0,48**.
- **Discrepancia interna:** el resumen afirma que las preferencias más fuertes fueron incertidumbre baja con
  sorpresa **alta** y que Gold 2019 también lo encontró; los resultados del mismo artículo dicen sorpresa
  **intermedia** (o de baja a intermedia), y Gold 2019 no mostró preferencia por la sorpresa alta en ningún
  contexto. El resumen exagera lo que hay en los datos.
- **fMRI:** la interacción IC × entropía **no es significativa en ninguna región a priori** (p sin corregir
  ≥ 0,297). Hay un grupo de vóxeles subumbral en el estriado (más bien dorsal, hacia el caudado) con un patrón
  cruzado **que no se parece al de la conducta**. La interacción sorpresa × agrado es significativa en el STG
  derecho (p FDR = 0,023), y en el estriado ventral solo un grupo de vóxeles (no la región a priori) se
  «parece» cualitativamente a un error de predicción de recompensa. Reconocen tamaños de efecto pequeños y
  posibles falsos positivos.
- **Aprendizaje:** lo enmarcan como el placer de aprender la estructura musical, pero **no lo miden**. Reconocen que IDyOM, nota a nota, puede no ser la herramienta para integrar a lo largo de una pieza, y
  que promediar sorpresa y agrado sobre 30 s borra la dinámica temporal.

---

## 4. Intentos posteriores de replicar o ampliar

### Mas-Herrero y Marco-Pallarés (2025), *PNAS*: la interacción, al revés
(Mas-Herrero es coautor de Gold 2019.)
- **Estímulos:** 3360 melodías de piano de **8,5 s** generadas con **Magenta** (con la «temperatura» de 0 a 2),
  medidas con IDyOM «con la misma configuración que Gold 2019» pero con la **LTM entrenada solo con 185 corales de
  Bach** (no con las 903 melodías). Se eligieron 240 en 16 celdas: 8 niveles de IC (de 4,5 a 10,5) × **2 niveles
  de entropía** (de 4,3 a 5,5, un rango estrecho), 15 por celda; IC y entropía **sin correlación** (r = 0,02). En
  las melodías generadas sin seleccionar correlacionaban r = 0,62.
- **Tarea:** **elección forzada entre pares** (120 ensayos), no una valoración de agrado. Online, Prolific
  (n = 144 tras exclusiones, de 180) y una réplica con estudiantes de Barcelona (n = 262, de 276).
- **Resultados:** IC lineal −0,25 y cuadrática −0,25 (U invertida **desplazada hacia lo predecible**); entropía
  lineal −0,12 (se prefiere la entropía baja); **interacción IC × entropía +0,10** (réplica: +0,12). **El punto
  óptimo de sorpresa sube con la entropía:** con entropía baja se prefieren sorpresas pequeñas, y con entropía
  alta, mayores. El modelo ganador (comparación bayesiana, probabilidad de excedencia 0,999) pone el punto óptimo
  de IC **proporcional a la entropía** (valor = −(IC − PreSS·Ent)²): la preferencia es por una razón IC/entropía
  constante por persona (PreSS ≈ 1,07–1,96 en los tres ejemplos). Fiabilidad test-retest a 6 meses: ICC = 0,67.
  A quien le gusta el jazz, su PreSS es más alto (β = 0,12; réplica 0,05).
- **Transferencia a música real:** 4 sonatas de Beethoven (n.º 19, 20, 29 y 32; fragmentos monofónicos de 63–75 s;
  n = 79 y 75): el modelo predice el placer declarado (β = 0,22, p = 0,004; réplica β = 0,14, **p = 0,047**). Son
  **4 estímulos** que también difieren en época, fama y tempo.
- Los autores atribuyen la interacción de Gold 2019 y Cheung 2019 al muestreo desigual y a la correlación IC–entropía:
  en ambos, lo preferido estaba en los cuadrantes peor muestreados. Además, con una interacción negativa, la música
  real (donde IC y entropía correlacionan positivamente) debería gustar poco.
- **El comentario de Belfi (2025)** dice que esto obligará a reinterpretar los resultados anteriores, y sin embargo
  **lee el resultado nuevo, de signo opuesto, también como prueba del aprendizaje.**

### Kathios et al. (2024), *Psychol. Sci.*: aprender un sistema nuevo (escala Bohlen-Pierce), 9 estudios, n = 1185
- Melodías en un sistema musical que nadie conoce; se manipula la exposición (de 0 a 16 veces) y el «error de
  predicción» (finales alterados). Estudios preregistrados.
- **Resultados:** el agrado **sube con la exposición** (β ≈ 0,03–0,06: pequeño) y **baja con el error de
  predicción**: los finales alterados gustan **menos** (β ≈ 0,05–0,12). El agrado responde más a las expectativas
  **verídicas** (esta melodía concreta) que a las **esquemáticas** (la gramática). Citan a Loui et al. (2010):
  escuchar muchas melodías sin repetir **enseña la gramática pero no cambia la preferencia**; repetir pocas sí.
- El agrado se valora **después** de la exposición, no durante la escucha.

### Ueno y Shimada (2024), *Brain Sci.* (solo resumen automático, sin verificar)
- 8 canciones reales grabadas, completas (de 3 a 5 min, pop, rock, jazz…), 15 oyentes japoneses y placer continuo
  (1–4). IC de IDyOM para melodía y armonía (LTM con 100 piezas pop del RWC); **no midieron la entropía**.
- **Correlación placer–IC: r = 0,096 en la melodía y r = 0,029 en la armonía (no significativa).** En música real y
  larga, la sorpresa de IDyOM apenas se relaciona con el placer momento a momento.

### Lo que no encontré
Ninguna réplica preregistrada y fuera de estos grupos de la silla de Cheung con acordes, ni de la interacción de
Gold con fragmentos. Ningún estudio de los leídos mide la **sorpresa bayesiana** (la KL entre el modelo antes y
después) ni el **progreso del aprendizaje** (la caída de la sorpresa futura), ni trabaja a escala de **frase o
sección**.

---

## 5. Resumen comparativo

| | Gold 2019 | Cheung 2019 | Gold 2023 | Mas-Herrero 2025 |
|---|---|---|---|---|
| Estímulo | 55 melodías reales MIDI, flauta, 30 s | 30 progresiones de acordes Billboard, 2,4 s/acorde | 50 de los de Gold 2019 | 240 melodías Magenta, 8,5 s |
| Medida | IC y entropía **medias por pieza** | IC y entropía **por acorde** | medias por pieza | medias por pieza, sin correlación por diseño |
| Variable dependiente | agrado por pieza (1–7); continuo promediado (est. 2) | agrado por acorde (media de 39 sujetos) | joystick promediado por pieza | elección entre pares |
| Efecto de la sorpresa | negativo + U pequeña (+1 punto de R²) | **negativo** (−0,33) | **solo lineal negativo** | U desplazada a lo predecible |
| Interacción | p = 0,06 (ANOVA por grupos) | −0,12; silla con la esquina buena extrapolada | silla sin coeficientes; sin efecto con 4 categorías | **+0,10/+0,12: al revés** |
| Aprendizaje medido | no | no | no | no |

---

## 6. Implicaciones para la hipótesis del aprendizaje

### Lo que la apoya (con cautela)
1. **El placer depende de la precisión del contexto, no solo de la sorpresa.** En los cuatro estudios, el efecto
   de la sorpresa depende de la entropía. Una medida de aprendizaje (cuánto se mueve el modelo) también depende de
   la precisión, así que encaja mejor que la IC sola. Mas-Herrero 2025 es lo más limpio: la sorpresa preferida es
   **proporcional a la incertidumbre**, lo que se acerca a un error de predicción ponderado por la precisión.
2. **La repetición inmediata baja el agrado** (Gold 2019, estudio 2): cuando ya no queda nada que aprender de la
   pieza, gusta menos. Es compatible, aunque los autores lo llaman aburrimiento.
3. **Aprender un sistema nuevo lleva a que guste** (Kathios 2024), y en conjunto lo aprendido acaba gustando.
4. En el cerebro, el estriado sigue la **incertidumbre** (Cheung) y no la sorpresa: compatible con querer
   información que resuelva la duda. Es una inferencia inversa débil.

### Lo que la contradice o la limita
1. **El hecho más robusto de toda esta literatura es que más sorpresa da menos agrado**, casi siempre con pendiente
   lineal negativa: Gold 2019, Gold 2023 (solo lineal), Cheung 2019 y 2024 (−0,32), Mas-Herrero 2025 (U desplazada
   hacia lo predecible), Kathios 2024 (los finales inesperados gustan menos) y el reanálisis de IDyOMpy. Una
   medida que **suma** el aprendizaje, y que por tanto crece con la sorpresa, iría en contra salvo que se diga con
   precisión qué sorpresa enseña y cuál es ruido. **Sumar la sorpresa bayesiana sin ese filtro premiaría lo que
   estos oyentes rechazan.**
2. **El dato se inclina por la confirmación, no por la información.** Los cuadrantes que mejor salen son el de
   incertidumbre alta con sorpresa baja (Gold 2019 y 2023) y, en Kathios, lo que **no** viola lo aprendido. Gustan
   las predicciones que se cumplen más que las actualizaciones grandes del modelo.
3. **Aprender la gramática no da preferencia por sí mismo:** según Kathios y Loui 2010, el agrado sigue a la
   expectativa **verídica** (esta melodía) y no a la **esquemática** (la gramática). La sorpresa bayesiana sobre los
   parámetros de un modelo de estilo es aprendizaje esquemático: justo lo que menos mueve el agrado en ese
   paradigma.
4. **La dirección de la interacción no es estable** (Gold y Cheung frente a Mas-Herrero). Que **ambas direcciones se
   hayan leído como prueba del aprendizaje** (Gold 2019, Cheung 2019, Mas-Herrero 2025 y Belfi 2025) muestra que
   la idea, tal como se usa, no es falsable. La hipótesis del proyecto debe fijar de antemano qué patrón la
   refutaría.
5. **El efecto Wundt no se mueve con 7 repeticiones** (Gold 2019): la preferencia sigue a una propiedad estable del
   estímulo (estilo, distancia al corpus de IDyOM, si al oyente le gusta el jazz) y no a lo que se aprende al
   escucharlo.
6. **Los efectos son pequeños y sobre todo individuales:** la curvatura añade cerca de 1 punto de R²; el R²
   individual medio es de 0,12–0,24; hay quien tiene la U al revés; el punto óptimo cambia con el gusto (jazz) y
   con la sofisticación perceptiva (Gold 2019: los más sofisticados prefieren *menos* sorpresa). No hay un oyente
   modelo; la «cantidad de aprendizaje» depende de qué modelo previo se le suponga.
7. **Con música real y larga, la relación casi desaparece:** placer–IC r ≈ 0,1 o menos en canciones completas
   (Ueno 2024, sin verificar a mano).

### Lo que no dice nada aunque lo parezca
1. **Los títulos y las discusiones sobre el «reward for learning».** Ninguno de los cuatro estudios principales mide
   el aprendizaje, ni la sorpresa bayesiana, ni el progreso del aprendizaje. La IC de IDyOM es sorpresa de Shannon,
   no actualización del modelo (aunque la STM aprenda, no se mide cuánto cambia). Cheung 2024 reconoce que la
   evidencia empírica está por demostrar.
2. **La «silla» de Cheung** como prueba de que gusta la sorpresa en contexto seguro: la esquina buena exige más de
   2,6 DT por debajo de la incertidumbre media (cálculo mío con la Table 1) y el contorno está extrapolado a ±4 DT.
3. **La fMRI.** La interacción de Cheung en amígdala e hipocampo es en sujetos que no valoraban el agrado; la de
   Gold 2023 no es significativa en las regiones a priori. Las regiones activas no demuestran aprendizaje ni
   placer.
4. **Los R² altos** (26–50 %): incluyen efectos aleatorios por sujeto o covariables acústicas y el agrado global.
   No es varianza explicada por la sorpresa ni por la incertidumbre.
5. **La escala de frase y sección.** Todo es nota a nota o acorde a acorde (Cheung), o un promedio de 30 s (Gold), y
   IDyOM es un modelo de Markov sin dependencias jerárquicas ni a distancia (lo reconoce Cheung 2024). **El peso de
   la frase y la sección de la hipótesis no tiene apoyo ni refutación aquí:** es terreno virgen.
6. **El agrado no es calidad.** Son oyentes poco expertos (percentil ~30), valorando agrado o placer de melodías de
   flauta MIDI, acordes isócronos o melodías de 8,5 s. Nada aquí mide el juicio de calidad de una obra, que es lo
   que la hipótesis quiere predecir. Las 4 sonatas de Beethoven de Mas-Herrero son la única música de concierto
   «real», y son 4 puntos que también difieren en época, fama y tempo.

### Consecuencias prácticas para la formulación y la falsación
- Escribir la ley como **progreso del aprendizaje** (lo que baja la sorpresa *futura* gracias a lo oído) o como
  sorpresa ponderada por la precisión y **acotada**, no como suma bruta de KL. Si no, choca con la pendiente
  negativa de la sorpresa, el resultado más replicado.
- Medirla con un modelo cuya actualización se pueda leer (Dirichlet con recuentos, o IDyOM con la KL entre las
  STM antes y después de cada evento) y compararla, **con los mismos estímulos**, contra la IC y la entropía: si no
  añade predicción por encima de la IC y la entropía, la hipótesis no aporta nada.
- Prever **qué la refutaría**: por ejemplo, que obras con más aprendizaje acumulado según el modelo (y misma IC
  media) no salgan mejor en la escala Bradley–Terry frente a las reales del proyecto, o que el efecto cambie de
  signo con el oyente modelo (corpus de entrenamiento).
- Controlar el **corpus del oyente modelo**: en Gold, la «complejidad» era en buena parte la distancia entre el jazz
  y unos corales.
- Para la frase y la sección hace falta un modelo jerárquico o de largo alcance. Con IDyOM solo se mide la
  superficie, y es justo la escala en la que la literatura encuentra efectos pequeños y negativos.
