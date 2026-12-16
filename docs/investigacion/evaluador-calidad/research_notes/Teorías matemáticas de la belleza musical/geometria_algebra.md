# Teoría matemática de la música (geometría, álgebra, topología, categorías) y la medida de la calidad musical

Notas de investigación (16-12-2026). Convención de grados de evidencia en todo el documento:
**[DEMOSTRADO]** = resultado matemático (teorema o hecho de construcción); **[EMPÍRICO]** = medido en corpus o con oyentes;
**[ESPECULATIVO]** = propuesta, interpretación o extrapolación, sin validación frente a la calidad.
Las afirmaciones que proceden de mi conocimiento de fondo y que no he podido verificar con una fuente en esta sesión van
en «Inferencias» o «Lagunas», marcadas como *(fondo, sin verificar)*.

Conclusión general adelantada: **ninguna de estas teorías propone, ni mucho menos valida, una medida de la calidad que
separe obras maestras de obras correctas.** Todas son teorías de *competencia* o de *estilo*: describen el espacio de
posibilidades (qué acordes son vecinos, qué conjuntos son «tonales», qué ritmos son equilibrados) y, en el mejor caso,
discriminan épocas, géneros o compositores. El propio Mazzola, el autor más ambicioso, reconoce que la estructura
matemática no garantiza buena música. Lo que sí ofrecen son **coordenadas** muy buenas para construir descriptores de
superficie y de estructura, con la misma limitación que el proyecto ya encontró con `superficie.py`: discriminan
procedencia, no valor.

---

## 1. Geometría de la conducción de voces (Tymoczko; Callender, Quinn y Tymoczko 2008) y los «cinco rasgos» de la tonalidad

### Takeaway
Los espacios orbifold de conducción de voces son un resultado matemático sólido que explica **por qué** el acorde
consonante (casi equidistante) permite conducciones de voces mínimas; los «cinco rasgos» de Tymoczko son una
caracterización cualitativa de la tonalidad, no una teoría cuantitativa de lo que hace buena una obra, y no he encontrado
ningún estudio que mida los cinco en un corpus y los relacione con la calidad.

### Cited Findings
- Bibliografía: Callender, Quinn y Tymoczko, «Generalized Voice-Leading Spaces», *Science* 320 (5874), 346–348, 18-4-2008
  — [Princeton, ficha](https://collaborate.princeton.edu/en/publications/generalized-voice-leading-spaces/).
- **[DEMOSTRADO]** Idea central del artículo: espacios cociente en los que cada punto es una clase de acordes y cada
  camino una clase de conducciones de voces; la estructura es una geometría continua, no una red discreta
  — [nota de prensa EurekAlert](https://www.eurekalert.org/news-releases/651284); [Princeton Alumni Weekly](https://paw.princeton.edu/article/grand-unified-theory-music).
- **[DEMOSTRADO]** Tymoczko (MTO 16.1, 2010) distingue grafos de «movimientos locales» de geometrías que respetan una
  distancia entre todos los objetos. El Tonnetz es solo local: Do mayor está a dos pasos de Fa mayor y a tres de Fa
  menor, aunque ir de Do a Fa menor exige menos movimiento total. El «Cube Dance» de Douthett y Steinbach sí respeta la
  distancia de conducción (suma de semitonos, métrica del taxi) — [Tymoczko, «Geometrical Methods in Recent Music Theory», MTO 16.1](https://mtosmt.org/issues/mto.10.16.1/mto.10.16.1.tymoczko.html).
- **[DEMOSTRADO]** La geometría funciona entre multiconjuntos de tamaño fijo; mezclar tamaños distorsiona las distancias
  (ejemplo del clúster cromático: un camino de 7 aristas cuya conducción mínima mueve al menos 15 semitonos)
  — [misma fuente](https://mtosmt.org/issues/mto.10.16.1/mto.10.16.1.tymoczko.html).
- Uso musical que Tymoczko sí afirma: Fa menor aparece como acorde de paso entre Fa mayor y Do mayor porque está cerca
  de Do por conducción; el IV–iv–I del XIX parte un movimiento de dos semitonos en dos semitonos, cosa que el Tonnetz no
  explica — [misma fuente](https://mtosmt.org/issues/mto.10.16.1/mto.10.16.1.tymoczko.html).
- **Sobre el valor**: el artículo no evalúa la calidad; critica expresamente el paso de leer la distancia en el grafo como
  medida de «desagrado» musical, que llama «a subtle leap» — [misma fuente](https://mtosmt.org/issues/mto.10.16.1/mto.10.16.1.tymoczko.html).
- Los cinco rasgos (charla de 2007, libro *A Geometry of Music*, OUP 2011): (1) movimiento melódico conjunto (las
  melodías se mueven por distancias cortas), (2) consonancia acústica, (3) consistencia armónica (las armonías de un
  pasaje son estructuralmente parecidas), (4) macroarmonía limitada (pocas clases de altura en espacios de tiempo
  moderados), (5) centricidad (una nota se oye más estable, más frecuente y meta del movimiento melódico)
  — [Wikipedia, «Macroharmony»](https://en.wikipedia.org/wiki/Macroharmony); [resumen en blog](https://trollatforestsquare.blogspot.com/2015/01/five-features-of-tonality.html); [Princeton, «Five components of tonality»](https://collaborate.princeton.edu/en/publications/five-components-of-tonality/fingerprints/).
- Tymoczko sostiene que tres de ellos (movimiento conjunto, macroarmonía limitada, centricidad) son comunes a casi toda la
  música humana, y que la consistencia armónica es el más específico de una cultura — [resumen en blog](https://trollatforestsquare.blogspot.com/2015/01/five-features-of-tonality.html).
- **[EMPÍRICO, indirecto]** No apareció ningún estudio que pruebe los cinco rasgos juntos en un corpus. Lo más cercano:
  un preprint de 2026 que compara el foco tonal (centricidad) entre el Distant Listening Corpus (clásico) y el Lakh MIDI
  Dataset (popular) con distribuciones de clases de altura y un Tonnetz bidimensional — [arXiv 2603.27035](https://arxiv.org/html/2603.27035v1);
  y un estudio en PLOS ONE (2019) sobre los cuartetos de Beethoven que usa la centricidad como una dimensión de la armonía
  tonal — [Moss et al., EPFL](https://infoscience.epfl.ch/record/265962/files/Statistical%20characteristics%20of%20tonal%20harmony%3A%20A%20corpus%20study%20of%20Beethoven%E2%80%99s%20string%20quartets.pdf?version=1).
- **[EMPÍRICO, en contra de la base perceptiva de la conducción]** Milne y Holland (2016, *J. Math. & Music*) midieron la
  distancia percibida entre tríadas: la distancia espectral de clases de altura y la del Tonnetz son las que más
  correlacionan con los datos (y entre sí) y superan a la referencia (contar notas comunes); **la distancia de conducción
  de voces rinde peor que la referencia** — [Open University, ORO](https://oro.open.ac.uk/45862); [DOI 10.1080/17459737.2016.1152517](https://informahealthcare.com/doi/abs/10.1080/17459737.2016.1152517).

### Inferences
- *(fondo, sin verificar)* El resultado matemático clave (Tymoczko, «The Geometry of Musical Chords», *Science* 2006, y
  CQT 2008) es que los acordes de *n* notas viven en el orbifold Tⁿ/Sₙ (toro de *n* dimensiones cociente por las
  permutaciones; equivalencias O, P, T, I, C), y que los acordes **casi equidistantes** (tríada mayor/menor, séptima de
  dominante, escala diatónica) están cerca del centro y se conectan con sus transportes por conducciones mínimas. De ahí la
  tesis: consonancia acústica y conducción eficiente son compatibles *porque* los acordes consonantes casi dividen la
  octava en partes iguales. Es una explicación de por qué el sistema tonal es viable, no un criterio de valor de una obra.
- Los cinco rasgos son **condiciones necesarias de tonalidad**, no de calidad: una pieza de manual y una obra maestra los
  cumplen por igual. Encaja con lo que el proyecto ya midió (el maestro está en una *banda*): un rasgo necesario no puede
  ordenar dentro de la banda.
- Medibles directamente con nuestras herramientas: (1) tamaño medio de salto melódico; (2) consonancia de los acordes;
  (3) varianza del tipo de acorde; (4) número de clases de altura por ventana de *k* compases (macroarmonía); (5) peso de
  la tónica y de las cadencias. Serían descriptores de estilo, útiles para detectar desviaciones gruesas («pastiche de
  LLM» con macroarmonía demasiado ancha), no para premiar.
- El dato de Milne y Holland desaconseja usar la **distancia de conducción** como proxy de «suavidad percibida» entre
  acordes; para eso rinde mejor el Tonnetz o la distancia espectral.

### Gaps
- No encontré el resumen oficial de CQT 2008 ni un estudio que mida los cinco rasgos sobre un corpus grande y los
  relacione con preferencia o con canon. Si existe, no aparece con búsquedas generales.
- No verifiqué si Tymoczko ha hecho estudios de corpus propios (p. ej., funciones armónicas en los corales de Bach) que
  vinculen sus rasgos con la calidad; *(fondo, sin verificar)* su trabajo de corpus que conozco es descriptivo (gramáticas
  de funciones), no evaluativo.

---

## 2. Transformada discreta de Fourier (DFT) de conjuntos de clases de altura y del tiempo (Quinn, Amiot, Yust)

### Takeaway
La DFT da coordenadas exactas e interpretables (diatonicidad, triadicidad, quintas) y un «plano tonal» que reproduce el
espacio de tonalidades de Krumhansl y Kessler sin escalado multidimensional; es la herramienta matemática más cercana a
la percepción tonal, pero sus propuestas sobre coherencia y forma son analíticas, no una medida de calidad validada.

### Cited Findings
- **[EMPÍRICO]** Yust («Probing Questions about Keys», MCM 2017): las distribuciones de clases de altura sacadas de
  corpus destacan siempre tres componentes de la DFT, f₅, f₃ y f₂; sus fases muestran una dependencia lineal que da un
  «índice tonal» — [Yust, BU OpenBU](https://open.bu.edu/handle/2144/39068); [PDF revisado](https://people.bu.edu/jyust/tonalDist_rev.pdf).
- **[DEMOSTRADO/EMPÍRICO]** Toro de fases (Ph₂, Ph₃, Ph₅): Ph₅ mide diatonicidad, Ph₃ conducción triádica y Ph₂ quintas.
  Los conjuntos tonales habituales (tríadas, quintas justas, unísonos, escalas diatónicas) caen en o cerca del plano
  Ph₂ + Ph₃ − Ph₅ = 0; **la distancia a ese plano se propone como medida de estabilidad tonal**, y la disposición de las
  tonalidades en él se parece al espacio de Krumhansl y Kessler — [Yust, resumen AMS 2017](https://community.ams.org/amsmtgs/2237_abstracts/1117-54-441.pdf).
- **[EMPÍRICO]** Los resultados de Krumhansl y Kessler (1982) se reproducen, sin MDS, tomando las fases de los componentes
  3 y 5 de la DFT de los perfiles de tonalidad; «el espacio tonal de Krumhansl es un espacio de fases» — [Yust, MCM 2017](https://open.bu.edu/handle/2144/39068); [diapositivas de Yust](https://sites.bu.edu/jyust/files/2022/09/shanahanSeminar2020.pdf).
- Amiot y Yust (MCM 2022, información no espectral invariante por transporte): el toro de φ₃ y φ₅ es un buen modelo de
  tonalidades y armonía — [Amiot y Yust, «nonspectral»](https://sites.bu.edu/jyust/files/2022/09/nonspectral.pdf).
- Referencias de método: Yust, «Schubert's Harmonic Language and Fourier Phase Spaces» (*J. Music Theory* 2015) y Amiot,
  *Music Through Fourier Space* (Springer 2016) — [Yust, Schubert DFT](https://people.bu.edu/jyust/revFinal_SchubertDFT.pdf).
- **[EMPÍRICO, ritmo]** Milne y Herff (*Cognition* 2020): el equilibrio (*balance*) y la uniformidad (*evenness*) de un
  ritmo se obtienen de la DFT del patrón periódico y son robustos a pequeñas perturbaciones temporales; con 177
  participantes y 1.252 ritmos, hay evidencia fuerte de que equilibrio, uniformidad y entropía de los intervalos entre
  ataques afectan a la memoria y al gusto — [EPFL Infoscience](https://infoscience.epfl.ch/record/280081?ln=en); [Western Sydney](https://researchers.westernsydney.edu.au/en/publications/the-perceptual-relevance-of-balance-evenness-and-entropy-in-music/).
- **[DEMOSTRADO]** «Equilibrio perfecto» (Milne, Bulger y Herff, *J. Math. & Music* 2017): un ritmo o escala con el
  centro de gravedad en el centro del círculo; puede darse sin uniformidad perfecta, así que hay patrones perfectamente
  equilibrados y claramente irregulares — [Macquarie, «Exploring the space of perfectly balanced rhythms and scales»](https://researchers.mq.edu.au/en/publications/exploring-the-space-of-perfectly-balanced-rhythms-and-scales/); [«Perfect balance: a novel principle…»](https://researchers.mq.edu.au/en/publications/perfect-balance-a-novel-principle-for-the-construction-of-musical/).

### Inferences
- *(fondo, sin verificar)* Definición: para un conjunto de clases de altura A ⊂ ℤ₁₂ (o su vector de pesos a), 
  f_k = Σ_{n} a(n)·e^{−2πikn/12}, k = 0…6. La magnitud |f_k| es invariante por transporte e inversión; la fase cambia con
  el transporte. |f₅| máximo ≈ diatonicidad (conjuntos máximamente uniformes en el ciclo de quintas), |f₃| ≈ triadicidad
  (cercanía a una tríada aumentada), |f₄| ≈ octatonicidad/disminuida, |f₆| ≈ tonos enteros, |f₂| ≈ cuartal/«cuartas y
  quintas», |f₁| ≈ clúster cromático. Quinn (≈2006–07) propuso usar estas magnitudes como «cualidades» de acorde; Amiot
  demostró que la uniformidad máxima equivale a maximizar algún |f_k|.
- *(fondo, sin verificar)* Yust, *Organized Time* (OUP 2018), aplica la misma idea al ritmo y a la forma (estructura
  temporal en varios niveles; DFT de patrones rítmicos). No he podido verificar si propone una medida de coherencia formal
  con validación perceptiva.
- **[ESPECULATIVO, propuesta para el proyecto]** La DFT es la base matemática más prometedora para un descriptor de
  *coherencia tonal a lo largo del tiempo*: la trayectoria de (|f₅|, Ph₅, Ph₃) por ventana de compases y la distancia al
  plano tonal darían una «curva de estabilidad». Hipótesis comprobable con el corpus: el maestro aleja y devuelve esa
  curva con una forma (salida y regreso, clímax tonal en el tercio final) que el pastiche no tiene. Esto sería una medida
  de *arquitectura*, no de calidad; habría que calibrarla como el resto de avisos (frente a reales, menores y LLM).
- El hallazgo de Milne y Herff es el único de esta sección **ligado al gusto de oyentes**, pero a nivel de patrones
  rítmicos aislados, no de obras.

### Gaps
- No pude leer el PDF de Yust (binario); faltan los corpus exactos y las cifras del «índice tonal».
- No encontré la dirección de los efectos sobre el gusto en Milne y Herff 2020 (si gustan más los ritmos equilibrados o
  los intermedios): la página de Western Sydney devolvió 403. Hay que leer el artículo (DOI 10.1016/j.cognition.2020.104233).
- No encontré ninguna validación de la DFT de Yust/Amiot frente a juicios de calidad de obras completas.

---

## 3. Teoría neorriemanniana y transformacional (Lewin, Cohn), Tonnetz y parsimonia

### Takeaway
La parsimonia (cambiar el mínimo de notas entre tríadas) es una propiedad matemática exacta de las operaciones P, L, R y
explica la conducción cromática del XIX, pero no hay experimentos que muestren que las progresiones parsimoniosas sean más
eficaces o mejores; la distancia en el Tonnetz sí predice la distancia percibida entre tríadas.

### Cited Findings
- **[DEMOSTRADO]** Cohn (1997) aprovecha que las operaciones P, L y R dejan fijas dos clases de altura para formular la
  parsimonia («ley del camino más corto»); para Cohn, son parsimoniosos los acordes consonantes relacionados por P₁,₀ o
  P₀,₁ — [Cohn, «Neo-Riemannian Operations, Parsimonious Trichords…», 1997](https://music.arts.uci.edu/abauer/201_2018/downloads/Cohn_Neo-Riemannian%20Operations97.pdf); [análisis posterior en arXiv](https://arxiv.org/pdf/1805.11087.pdf).
- **[DEMOSTRADO]** Ciclos hexatónicos (Cohn 1996, 2000: «Norte, Sur, Este, Oeste»), ciclos de máxima suavidad; *Audacious
  Euphony* (2012) unifica ciclos hexatónicos y regiones de Weitzmann en un solo modelo para las 24 tríadas
  — [arXiv 1805.11087](https://ar5iv.arxiv.org/html/1805.11087); [Cohn, introducción a la teoría neorriemanniana](https://music.arts.uci.edu/abauer/3.1/notes/Cohn_Intro_nRT.pdf).
- **[EMPÍRICO]** Milne y Holland (2016): la distancia del Tonnetz y la distancia espectral son las que mejor predicen la
  distancia percibida entre tríadas; la de conducción de voces, peor que contar notas comunes; los autores proponen la
  distancia espectral como base psicoacústica del Tonnetz — [ORO](https://oro.open.ac.uk/45862).
- La asimetría es importante en la percepción musical, lo que choca con métricas de conducción simétricas
  — [resumen de la búsqueda sobre Milne y Holland, Western Sydney](https://researchers.westernsydney.edu.au/en/publications/empirically-testing-tonnetz-voice-leading-and-spectral-models-of-/).
- No encontré ningún experimento que pruebe directamente si los ciclos hexatónicos o la parsimonia PLR se perciben como
  más suaves o más eficaces — (búsqueda negativa; véase Lagunas).

### Inferences
- *(fondo, sin verificar)* Lewin, *Generalized Musical Intervals and Transformations* (1987): un GIS es (S, IVLS, int),
  con S un conjunto de objetos, IVLS un grupo de intervalos e int: S×S→IVLS que cumple int(r,s)·int(s,t)=int(r,t) y
  unicidad de destino; la «actitud transformacional» pregunta «si estoy en s y quiero llegar a t, ¿qué gesto hago?». Es un
  lenguaje de descripción, deliberadamente sin juicio de valor. Cohn («sobredeterminación» de la tríada) sostiene que la
  tríada es a la vez acústicamente consonante y óptima para la conducción parsimoniosa, una coincidencia matemática de
  ℤ₁₂ que explica su papel, no el valor de una obra.
- **[ESPECULATIVO]** Las «afirmaciones cuantitativas sobre por qué una progresión es eficaz» se reducen en esta tradición
  a la suavidad (pocos semitonos, notas comunes). Pero la armonía funcional (V–I) no es la más parsimoniosa: la eficacia
  tonal depende de función y expectativa, no solo de distancia. La parsimonia explica el *color* romántico, no la
  *direccionalidad*.
- Para el proyecto: el Tonnetz (o la distancia espectral) sería la métrica adecuada si se quiere medir la «distancia
  armónica recorrida» de una obra (p. ej., cuánto se aleja el clímax del centro). Es descriptivo.

### Gaps
- Ningún estudio encontrado relaciona el uso de transformaciones neorriemannianas con preferencia o con canon.
- No verifiqué el texto completo de Milne y Holland (tamaño del efecto, muestra).

---

## 4. Mazzola, *The Topos of Music* (2002): teoría categórica y topos, y teoría de la interpretación (rubato)

### Takeaway
Mazzola construye el aparato formal más general (denotadores, formas, topos de prehaces, campos de interpretación), con
un capítulo de «Estética y clasificación», pero no da una definición matemática de «buena composición»; él mismo afirma
que el patrón matemático no garantiza buena música. Su teoría de la interpretación sí es operativa (campos vectoriales de
tempo, interpretación inversa), sin criterio validado de calidad.

### Cited Findings
- El tomo II de *The Topos of Music* (2.ª ed., Springer) desarrolla la teoría de la interpretación con geometría
  diferencial: campos vectoriales de interpretación que generalizan tempo y afinación, representables como jerarquías de
  curvas de tempo — [Springer, *Topos of Music II*](https://www.springer.com/978-3-319-64443-1); [Springer, ficha](https://www.springer.com/book/9783319644448).
- Interpretación inversa: recuperar la conformación expresiva a partir de una grabación (emparejar eventos simbólicos y
  sonoros y luego calcular los campos de interpretación) — [Müller y Mazzola, *Computer Music Journal* 2003](https://www.continuum-hypothesis.com/music/Mller-ExtractionExpressiveShaping-2003.pdf).
- Capítulo «Schumann's Träumerei: Argerich vs. Horowitz»: aplica la teoría inversa a los campos agógicos medidos por Bruno
  Repp (1992, *JASA*) en grabaciones de Argerich y Horowitz — [Springer, capítulo](https://link.springer.com/chapter/10.1007/978-3-642-11838-8_26).
- El tomo I contiene un capítulo «Esthetics and Classification»; la ficha solo da el título — [Springer, *Topos of Music* I](https://rd.springer.com/chapter/10.1007/978-3-319-64364-9_17).
- **Clave**: según Marsden, Mazzola señaló en su ponencia que el patrón y la restricción matemáticos no garantizan buena
  música, y objeta a la música sin «profundidad semiótica» — [Marsden, *J. Math. & Music* 2012](https://www.lancaster.ac.uk/staff/marsdena/publications/MarsdenJMM2012D.pdf).

### Inferences
- *(fondo, sin verificar)* Elementos de Mazzola con valor operativo: (a) **pesos analíticos** (métrico, melódico,
  armónico) calculados con su «análisis métrico interno» (metros locales), que en RUBATO alimentan el tempo y la
  dinámica: la interpretación «buena» es la que hace audible la estructura analítica; (b) su **modelo de contrapunto**:
  la dicotomía consonancia/disonancia es autocomplementaria por la simetría afín x ↦ 5x+2 de ℤ₁₂, y de ella deduce reglas
  de Fux (prohibición de quintas paralelas), luego reformulado computacionalmente (Agustín-Aquino, Junod y Mazzola,
  *Computational Counterpoint Worlds*, 2015). Es lo más cercano a «derivar reglas de buen oficio de la simetría»
  **[DEMOSTRADO como modelo; EMPÍRICO solo en que reproduce las reglas de Fux]**, pero es una gramática, no una medida
  de calidad.
- **[ESPECULATIVO]** La idea de Mazzola de que la interpretación expresa el análisis (el rubato sigue los pesos) coincide
  con lo que el proyecto ya hace en `interpretar.py` (jerarquía de fronteras). Ofrece una justificación teórica, no un
  criterio de valor.
- La teoría categórica (denotadores, topos) es un lenguaje de representación de enorme generalidad; su generalidad es
  precisamente lo que le impide discriminar obras: cualquier obra es un denotador.

### Gaps
- No pude leer el capítulo «Esthetics and Classification»: no sé si contiene una propuesta formal de valor estético
  (sospecho, *(fondo, sin verificar)*, que trata de clasificación de motivos por orbitas de grupos y de la semiótica del
  valor, sin una función de calidad).
- No encontré reseñas críticas que evalúen empíricamente las predicciones de RUBATO frente a grabaciones de referencia.

---

## 5. Análisis topológico de datos (homología persistente) y modelos de red o grafo de la armonía

### Takeaway
La homología persistente sobre el Tonnetz deformado y las redes de transiciones distinguen estilos, formas y épocas
(huella topológica, entropía de red), pero ningún trabajo encontrado distingue calidad; son clasificadores de procedencia.

### Cited Findings
- **[EMPÍRICO]** Bergomi, Baratè y Di Fabio (arXiv 2016, «Towards a topological fingerprint of music»): interpretan el
  Tonnetz como superficie poliédrica (complejo simplicial), lo deforman según las alturas tocadas y sus duraciones,
  describen la deformación con homología persistente y clasifican estilos por agrupamiento jerárquico de las huellas
  topológicas — [arXiv 1602.00739](https://arxiv.org/abs/1602.00739v1). La página no da conjuntos de datos ni precisiones.
- Bergomi y Baratè (2020, *J. Math. & Music*), «Homological persistence in time series: an application to music
  classification»: extienden el método a series temporales y discuten la granularidad temporal óptima por género en tres
  colecciones — [PDF, Univ. de Estrasburgo](https://math-musique.pages.math.unistra.fr/biblioth%C3%A8que/2020%20-%20BERGOMI%20-%20Homological%20persistence%20in%20time%20series,%20an%20application%20to%20music%20classification.pdf); tesis de Bergomi (Milán, 2015) — [AIR Unimi](https://air.unimi.it/handle/2434/339068).
- **[EMPÍRICO]** Redes de transiciones de notas en Bach (Kulkarni, Bassett y col., *Physical Review Research* 2024): las
  formas se distinguen por la entropía; los corales tienen la entropía más baja y las tocatas y preludios la más alta;
  las redes de Bach tienen más entropía que redes aleatorias del mismo tamaño («equilibrio estructurado entre regularidad
  y variabilidad») — [APS Physics](https://physics.aps.org/articles/pdf/10.1103/Physics.17.21); [arXiv 2301.00783](https://ar5iv.labs.arxiv.org/html/2301.00783); [Penn Engineering](https://www.engineering.upenn.edu/stories/the-structure-of-sound-network-insights-into-bachs-music/).
- **[EMPÍRICO]** Buongiorno Nardelli: redes armónicas de Josquin a Brahms; la entropía por difusión y la divergencia de
  Kullback–Leibler de la matriz de grados condicional **aumentan** a lo largo de los siglos (complejidad armónica
  creciente); los autores reconocen alcance limitado — [*Advances in Complex Systems* 2022, IDEAS](https://ideas.repec.org/a/wsi/acsxxx/v25y2022i05n06ns0219525922400082.html).
- Gomez, Lorimer y Stoop: redes de coocurrencia armónica con 4 preludios y 4 fugas del *Clave bien temperado* I; generan
  música artificial que refleja los estilos — [Scribd, Gomez 2014](https://www.scribd.com/document/600416968/gomez2014-2).
- **[EMPÍRICO]** Weiß, Mauch, Dixon y Müller (2019): «curvas de evolución» de transiciones de acordes, intervalos y
  complejidad tonal (estimada desde el audio; las modulaciones la aumentan) y agrupamiento no supervisado por año,
  obra y compositor — [manuscrito QMUL](https://webspace.eecs.qmul.ac.uk/s.e.dixon/pub/2018/2017_WeissMDM_StyleClustering_MS.pdf); [suplemento](https://webspace.eecs.qmul.ac.uk/s.e.dixon/pub/2018/2017_WeissMDM_StyleClustering_Supplem.pdf).
  Extensiones a música coral (5.773 pistas) y Carus-Verlag — [Henzel, Müller y Weiß 2025](https://www.audiolabs-erlangen.com/content/05_fau/professor/00_mueller/03_publications/2025_HenzelMW_StyleEvolution_CHR_ePrint.pdf).
- **[EMPÍRICO]** Moss et al. (2023): el material tonal se expande gradualmente en la línea de quintas; González-Espinoza
  y Plotkin (2023): los clásicos usan armonías más simples (menos cromáticas) que los barrocos — [Humanities and Social Sciences Communications 2024](https://link.springer.com/10.1057/s41599-024-03168-1).

### Inferences
- Todos estos descriptores **ordenan épocas y formas**, no calidad. La entropía que crece con la historia no puede ser una
  medida de valor (Brahms no es «mejor» que Bach por tener más entropía).
- El dato de Bach (más entropía que lo aleatorio del mismo tamaño, y entropía según la forma) **coincide con la «banda» del
  proyecto**: el maestro no minimiza ni maximiza la entropía; la ajusta al carácter. Un descriptor útil sería «entropía
  de transiciones relativa a la forma/carácter», calibrada con el corpus por carácter, como ya se hizo en 2.3.
- **[ESPECULATIVO]** La homología persistente podría capturar la «forma» de una obra en el Tonnetz (cuántos ciclos
  armónicos cierra, qué regiones visita y vuelve). Hipótesis: las obras maestras cierran ciclos largos (salida y retorno)
  donde el pastiche deja componentes sueltas. Nadie lo ha probado frente a calidad.

### Gaps
- No encontré los resultados cuantitativos de Bergomi (precisión, estilos) ni ningún TDA aplicado a calidad o canon.
- No verifiqué otros trabajos de TDA musical (p. ej., *(fondo, sin verificar)* Tran, Park y Jung sobre música coreana
  con homología persistente usada para generar).

---

## 6. Simetría, teoría de grupos, «unidad en la variedad», autorreferencia y geometría del ritmo (Toussaint)

### Takeaway
Las formalizaciones de la belleza como relación orden/complejidad (Birkhoff) y sus herederas tienen apoyo empírico solo
en forma de U invertida con estímulos simples; la uniformidad y el equilibrio rítmico afectan al gusto en patrones
aislados (Milne y Herff), pero no existe una medida de simetría o de «unidad en la variedad» validada para obras.

### Cited Findings
- **[ESPECULATIVO → EMPÍRICO parcial]** Birkhoff: medida estética M = O/C (orden entre complejidad). Gilden y col.
  (*Music Perception* 2007) probaron melodías 1/f^β: fuera de 0,67 ≤ β ≤ 2,35 no se perciben como musicales, y la
  preferencia («melodicidad») culmina cerca de β ≈ 1,50; la complejidad percibida la determina la distribución de
  intervalos (se prefieren intervalos pequeños) — [Gilden, UT Austin](https://labs.la.utexas.edu/gilden/files/2016/04/fractalmusic.pdf); [Beauvois, «Quantifying aesthetic preference…»](https://researchgate.net/profile/Michael-Beauvois/publication/240759806_Quantifying_Aesthetic_Preference_And_Perceived_Complexity_For_Fractal_Melodies/links/5a5a48d6aca2727d60860cfa/Quantifying-Aesthetic-Preference-And-Perceived-Complexity-For-Fractal-Melodies.pdf).
- **[EMPÍRICO]** La literatura apoya una U invertida entre gusto y complejidad, con estímulos reales y artificiales; Eysenck
  propuso M = O × C en vez del cociente; la relación depende de la pericia — [Orr y Ohlsson 2005, gwern](https://www.Gwern.net/doc/psychology/novelty/2005-orr.pdf).
- Modelos orden-complejidad recientes para partituras homofónicas (armonía, simetría, entropía, complejidad K): por falta
  de datos con valoraciones subjetivas usan medidas «objetivas» tradicionales; **no validados frente a oyentes**
  — [arXiv 2301.05908](https://arxiv.org/pdf/2301.05908); [arXiv 2304.11521](https://arxiv.org/pdf/2304.11521); [arXiv 2402.08300](https://arxiv.org/pdf/2402.08300).
- Ensayo «On the mathematics of beauty: beautiful music» — [arXiv 1707.06510](https://arxiv.org/pdf/1707.06510) (no leído).
- **[EMPÍRICO]** Ritmo: equilibrio, uniformidad (DFT) y entropía de intervalos afectan a memoria y gusto (177 oyentes, 1.252
  ritmos) — [Milne y Herff 2020, EPFL](https://infoscience.epfl.ch/record/280081?ln=en).
- **[EMPÍRICO]** La síncopa es la forma de complejidad rítmica que más ganas de moverse y más placer provoca (Witek et
  al. 2014, citado en) — [Frontiers 2024, PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC10911290). Una tesis de McGill evalúa
  las medidas de complejidad métrica y de «off-beatness» de Toussaint frente a datos experimentales (complejidad, no
  gusto) — [McGill eScholarship](https://escholarship.mcgill.ca/downloads/rn301491t).

### Inferences
- *(fondo, sin verificar)* Toussaint, *The Geometry of Musical Rhythm* (CRC, 2013; 2.ª ed. 2019): ritmos euclídeos E(k,n)
  (k ataques repartidos lo más uniformemente posible en n pulsos, algoritmo de Euclides/Bjorklund); uniformidad máxima
  (Clough y Douthett); muchos patrones tradicionales (tresillo E(3,8), cinquillo E(5,8), bembé E(7,12)) son euclídeos.
  En «The Rhythm that Conquered the World: What makes a "good" rhythm good?» Toussaint propone que el son clave destaca
  por propiedades geométricas (casi uniformidad, distancia, «off-beatness»), una **propuesta de calidad
  [ESPECULATIVO]** basada en popularidad cultural, no en experimentos con oyentes.
- *(fondo, sin verificar)* Simetría y ruptura de simetría: la teoría de grupos describe transformaciones de motivos
  (transporte, inversión, retrogradación: grupo diédrico D₁₂ en ℤ₁₂ y sus extensiones); Hofstadter (*Gödel, Escher,
  Bach*) usa el canon cangrejo y la autorreferencia como metáfora. Ninguna de las dos aporta una medida validada.
  «Unidad en la variedad» (Hutcheson) es la idea de fondo de Birkhoff y, en psicología, de la U invertida y de la teoría
  de la expectativa (Meyer, Huron); su formalización más seria es informacional (entropía y sorpresa), que queda fuera
  de esta nota.
- **[ESPECULATIVO, propuesta]** La U invertida de Gilden y el dato de Bach (más entropía que lo aleatorio, según la forma)
  convergen con la banda del proyecto: la calidad no es un extremo de ninguna escala geométrica, sino una **zona** que
  depende del carácter. Una medida derivable: distancia de una obra al centro de la nube de maestros de su carácter en un
  espacio de descriptores matemáticos (|f₅|, |f₃| por ventana; tamaño de conducción; macroarmonía; uniformidad y
  equilibrio rítmicos; entropía de transiciones; huella persistente). Sería un detector de «fuera de banda», como
  `evaluador.py`, y heredaría su límite: dentro de la banda no ordena.

### Gaps
- No verifiqué ningún experimento que relacione los ritmos euclídeos o la uniformidad máxima con la preferencia de
  oyentes; el único estudio con gusto es Milne y Herff 2020, y no conseguí la dirección de los efectos.
- No leí el ensayo de arXiv 1707.06510 ni el capítulo de Toussaint sobre el «buen» ritmo.

---

## Síntesis para el evaluador de calidad

| Teoría | Qué da | Estatus | ¿Mide calidad? |
|---|---|---|---|
| Orbifolds de conducción (CQT 2008) | Distancias exactas entre acordes; por qué los casi equidistantes conducen bien | Demostrado | No; Tymoczko rechaza leer distancia como valor; la distancia de conducción predice mal la distancia percibida |
| Cinco rasgos de la tonalidad | Condiciones necesarias de tonalidad | Cualitativo; sin prueba de corpus conjunta | No (necesarias, no suficientes) |
| DFT de clases de altura (Quinn, Amiot, Yust) | Diatonicidad, triadicidad, plano tonal, estabilidad tonal; reproduce Krumhansl–Kessler | Demostrado + empírico (perfiles de tonalidad) | No validado; candidato a curva de arquitectura tonal |
| Neorriemanniana y Lewin | Parsimonia, ciclos hexatónicos, lenguaje transformacional | Demostrado; Tonnetz ≈ distancia percibida | No |
| Mazzola (topos, interpretación) | Lenguaje universal; campos de tempo; contrapunto por simetría | Demostrado como modelo | No; el autor dice que la estructura no garantiza buena música |
| Homología persistente y redes | Huellas de estilo; entropía por forma y época | Empírico (estilo, forma, época) | No; discrimina procedencia |
| Birkhoff, U invertida, ritmo DFT | O/C, preferencia por complejidad intermedia, gusto por equilibrio/uniformidad | Empírico con estímulos simples | Solo en estímulos aislados; no en obras |

Conclusión: la matemática de la música aporta **coordenadas** y **condiciones de posibilidad**, y la evidencia
empírica que existe sostiene una zona intermedia (U invertida, banda), no un máximo. Ninguna fuente encontrada propone
y valida una medida que separe obras maestras de obras competentes del mismo estilo.
