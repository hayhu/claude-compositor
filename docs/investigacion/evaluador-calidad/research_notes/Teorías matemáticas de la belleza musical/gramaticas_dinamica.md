# Teorías matemáticas de la estructura y el placer musical: (a) gramáticas y jerarquía; (b) sistemas dinámicos, osciladores neuronales, consonancia, ritmo y tensión

Notas de investigación (16-12-2026). Marcas de evidencia usadas en todo el documento:
**[PROBADO]** resultado replicado y aceptado; **[APOYADO]** hay datos a favor, pero limitados (un estudio, pocas piezas, un idioma musical); **[ESPECULATIVO]** propuesta teórica sin prueba empírica; **[PROPUESTA AUDAZ, NO PROBADA]** idea nuestra, para el evaluador del proyecto.

## 1. Gramáticas generativas de la música tonal: ¿la profundidad o la verosimilitud del análisis miden la coherencia o la calidad?

### Takeaway
Hay formalismos maduros (GTTM y sus versiones computables, la sintaxis generativa de la armonía de Rohrmeier, las gramáticas probabilísticas de Harasim–Rohrmeier–O'Donnell, el modelo probabilístico schenkeriano de Kirlin–Jensen, las protovoces de Finkensiep), y uno de ellos ya predice algo de la percepción. Pero **no encontré ningún trabajo que proponga la profundidad del árbol o la verosimilitud del análisis como medida de calidad**, ni que compare compositores, o música humana frente a generada, por esa vía. Es un hueco real.

### Cited Findings

**GTTM y sus formalizaciones (Hamanaka)**
- GTTM (Lerdahl y Jackendoff, 1983) tiene cuatro componentes jerárquicos: agrupación, estructura métrica, reducción por intervalos temporales (*time-span*) y reducción prolongacional. Cada uno se define con reglas de buena formación (estructuras admisibles) y reglas de preferencia (cuál se prefiere). El modelo de tensión de 2007 parte del componente prolongacional — [Lerdahl y Krumhansl 2007, copia en Zenodo](https://zenodo.org/records/887020/files/11799349_Modeling_Musical_Tension.pdf).
- Las reglas de preferencia de GTTM son ambiguas, porque no dicen cuánto pesa cada una. Hamanaka, Hirata y Tojo las parametrizaron (exGTTM) y las implementaron como ATTA (*Automatic Time-span Tree Analyzer*), con **46 parámetros ajustables a mano** — [ISMIR 2009](https://archives.ismir.net/ismir2009/paper/000066.pdf); [JSAI 2016](https://www.ai-gakkai.or.jp/jsai2016/webprogram/2016/pdf/131.pdf).
- Hacia 2015 reformularon la reducción *time-span* como una **gramática probabilística independiente del contexto (PCFG)**, que busca el árbol más probable — [JSAI 2015](https://www.ai-gakkai.or.jp/jsai2015/webprogram/2015/pdf/2C5-OS-21b-1.pdf).
- deepGTTM-IV (CMMR 2023) obtiene el árbol *time-span* por reducciones sucesivas sobre una matriz. Los autores declaran árboles correctos en **29 de 30 piezas**. Es un conjunto pequeño y no he visto evaluación independiente. deepGTTM-II se preentrenó con 15 000 piezas etiquetadas automáticamente y se ajustó con 300 etiquetadas a mano — [Zenodo, CMMR 2023](https://zenodo.org/records/10114163); [IPSJ](https://ipsj.ixsq.nii.ac.jp/record/170549/files/IPSJ-MUS16112005.pdf).

**Sintaxis generativa de la armonía (Rohrmeier)**
- Rohrmeier (2011), «Towards a generative syntax of tonal harmony» (*Journal of Mathematics and Music*): una gramática independiente del contexto en niveles (frase → regiones funcionales T/D/S → grados → acordes), con reglas de prolongación y preparación (dominantes secundarias) y modulación como cambio de tonalidad local — [ficha](https://www.bohrium.com/paper-details/towards-a-generative-syntax-of-tonal-harmony/811656954416988161-963).
- Rohrmeier (2020), «The Syntax of Jazz Harmony: Diatonic Tonality, Phrase Structure, and Form», en ***Music Theory & Analysis*** 7(1):1–62 (no en *Music Theory Online*). Dice que los acordes forman dependencias jerárquicas anidadas de dos tipos básicos, **preparación** y **prolongación**. La misma gramática abarca diatonía, modulación incrustada, préstamo y sustitución, y la segunda parte la extiende a la relación entre frases y a la forma (blues, derivación plagal) — [Zenodo](https://zenodo.org/records/4618222); [EPFL DCML](https://www.epfl.ch/labs/dcml/a-grammar-theory-of-jazz-harmony/).

**Gramáticas probabilísticas y análisis (Harasim, O'Donnell, Rohrmeier)**
- Harasim, Rohrmeier y O'Donnell (ISMIR 2018, pp. 152–159), «A Generalized Parsing Framework for Generative Models of Harmonic Syntax»:
  - introducen las *Abstract Context-Free Grammars*, que generalizan las CFG para manejar estructuras de rasgos;
  - las aplican a la sintaxis armónica del jazz y aprenden las probabilidades con inferencia variacional estocástica;
  - reconocen que entonces **no existía ningún corpus de análisis jerárquicos anotados por expertos** con el que comparar.

  Fuentes: [ISMIR 2018 PDF](https://ismir2018.ismir.net/doc/pdfs/258_Paper.pdf); [arXiv 1710.11301](https://arxiv.org/abs/1710.11301).
- Continuación: «Harmonic Syntax in Time» (ISMIR 2019) añade el ritmo armónico al modelo — [EPFL](https://infoscience.epfl.ch/record/273863/files/ismir2019_paper_000039.pdf).
- **[APOYADO]** Herff, Harasim, Cecchetti, Finkensiep y Rohrmeier (CogSci 2021), «Hierarchical syntactic structure predicts listeners' sequence completion in music». Fuente de todo este punto: [eScholarship](https://escholarship.org/content/qt9w44g4x1/qt9w44g4x1_noSplash_a4af1633fc409e5a5cecee04a798559e.pdf).
  - Corpus: los modelos se entrenaron con **150 temas de jazz anotados por expertos**.
  - Frente al análisis experto, en 150 piezas no vistas, el modelo jerárquico acierta claramente más que el azar (βH = 1,61, Odds > 9999); el de bigramas, no (βB = −0,11).
  - Experimento: a 150 oyentes se les cortaban de 0 a 3 acordes al final de la frase y respondían cuántos faltaban para cerrarla. Las predicciones jerárquicas superan a las de bigramas: la diferencia es pequeña (|ΔELPD| = 1,7), pero aportan información propia (βH = 0,18; interacción H:B, β = 0,17).
  - Las predicciones de los dos modelos correlacionan r = 0,72.
  - El modelo jerárquico que favorece completar con menos acordes predice mejor que el de prior uniforme.

**Schenker probabilístico y protovoces**
- Kirlin y Jensen: un modelo formal y probabilístico del análisis schenkeriano, con un algoritmo eficiente que encuentra el análisis más probable (ISMIR 2011) y aprendizaje supervisado (AAAI 2015). Se entrena con SCHENKER41: 41 fragmentos con su análisis, tomados de tres manuales y de un experto. Kirlin lo presenta como «el primer enfoque computacional completamente guiado por datos» del análisis jerárquico — [ISMIR 2011](https://archives.ismir.net/ismir2011/paper/000091.pdf); [AAAI 2015](https://ojs.aaai.org/index.php/AAAI/article/view/9476); [tesis](https://www.cs.rhodes.edu/~kirlinp/diss.html).
- Kirlin (2016), «Analysis of analysis», en *Journal of Mathematics and Music*: estudia qué rasgos (grado de la escala, armonía, peso métrico) pesan más en el acierto del algoritmo — [PDF](https://www.cs.rhodes.edu/~kirlinp/papers/kirlin16analysis.pdf).
- Finkensiep y Rohrmeier (ISMIR 2021): las **protovoces** son estructuras de tipo voz, construidas con operaciones recursivas primitivas que forman una jerarquía de tipo gramatical. Un analizador de cartas (*chart parser*) infiere la estructura de la polifonía libre. Los autores advierten que aún no modelan ritmo, metro, armonía, forma ni motivos — [EPFL](https://infoscience.epfl.ch/record/290874).
- Otro grupo (Hahn, Zhu, Mak, Rudin y Jiang, KDD 2023) usa una PCFG inspirada en Schenker para **generar** melodías; no la usa para evaluarlas — mencionado en [búsqueda; ficha de Kirlin](https://www.cs.rhodes.edu/~kirlinp/diss.html) (sin verificar a fondo).

**Profundidad del árbol como métrica**
- Lo más cercano a una métrica de profundidad es una «distancia de profundidad media» entre árboles armónicos (cociente de las profundidades medias de las hojas). Sirve para comparar un árbol con su referencia, no para juzgar calidad — [arXiv 1912.12362](https://arxiv.org/pdf/1912.12362).
- Comparando anotaciones jerárquicas de estructura, los métodos automáticos dan jerarquías **mucho más profundas** que las humanas: más profundidad no significa mejor análisis — [Frontiers 2017](http://journal.frontiersin.org/article/10.3389/fpsyg.2017.01337/full).
- En generación de melodías, generar primero un esqueleto (melodía básica y ritmo) da mejores valoraciones que generar sin él. Los oyentes distinguen la canción humana de la generada sobre todo por la repetición exacta — [arXiv 2109.00663](https://arxiv.org/pdf/2109.00663).

### Inferences
- **[APOYADO]** La jerarquía armónica tiene correlato cognitivo (Herff 2021; Koelsch 2013, en la sección 2), pero el efecto en no expertos es **pequeño** (|ΔELPD| = 1,7) y solo se ha medido en el cierre de frases de jazz, no en el placer ni en la calidad.
- **[ESPECULATIVO]** Que se pueda analizar con una gramática (buena formación) es una condición necesaria baja: casi toda armonía tonal correcta se deja analizar, también la de un compositor menor o la de un LLM competente. No discriminaría dentro de la «banda» del proyecto: como mucho, filtraría errores sintácticos gruesos.
- **[ESPECULATIVO]** La verosimilitud del análisis premia lo típico. Igual que la superficie del maestro en el proyecto (que se invierte frente al compositor menor), una log-verosimilitud alta favorecería al compositor de catálogo. Si sirve de algo, será por su **forma** (dónde están las sorpresas en el árbol), no por su valor medio.
- La literatura está muy sesgada hacia el **jazz** (porque existe un banco de árboles anotados por expertos), y apenas hay árboles anotados de música de cámara clásica. Para usar estas gramáticas habría que trasladar la de Rohrmeier 2011 a nuestro cifrado del `plan.toml`.

### Gaps
- No encontré ningún estudio que compare la profundidad o la verosimilitud del árbol **entre compositores**, ni **entre música humana y generada**, como indicador de calidad.
- No verifiqué el trabajo de Alan Marsden (análisis schenkeriano por ordenador, *JNMR* 2010) ni la tesis de Finkensiep (2023, polifonía libre): solo los cito de memoria y no aporto sus datos.
- No pude ver la exactitud numérica de Kirlin–Jensen (por ejemplo, el porcentaje de aristas correctas).

## 2. Recursión y jerarquía como firma de la música humana; tensión y resolución como árbol (Lerdahl, Farbood)

### Takeaway
La jerarquía (recursiva o no) es la firma teórica más citada de la música humana, y hay pruebas neurales de que se procesan dependencias anidadas. El modelo de tensión de Lerdahl convierte el árbol prolongacional en una **curva numérica de tensión** que predice bien la tensión que juzgan los oyentes. Es la pieza más directamente utilizable con partituras simbólicas. Pero nadie ha mostrado que lo que el oyente **valora** sea la buena formación a varios niveles.

### Cited Findings
- **[APOYADO]** Koelsch, Rohrmeier, Torrecuso y Jentschke (*PNAS* 2013) muestran que los oyentes procesan dependencias anidadas y no locales en corales de Bach. Los autores señalan que la jerarquía de muchas piezas supera con mucho la complejidad estructural de las oraciones más elaboradas — [PNAS](https://pnas.org/content/110/38/15443).
- **[ESPECULATIVO, influyente]** Fitch (2013) separa la percepción del pulso de la del metro. Describe el metro como «árboles en el tiempo» y la sintaxis rítmica como una forma descuidada de sintaxis musical — [Frontiers in Systems Neuroscience](https://frontiersin.org/articles/10.3389/fnsys.2013.00068/full).
- Martins, Gingras, Puig-Waldmüller y Fitch (2017) estudian la representación de «fractales musicales» (estructuras recursivas) y citan a Jackendoff y Lerdahl (2006) entre quienes tratan la música como recursiva — [PMC5348576](https://pmc.ncbi.nlm.nih.gov/articles/PMC5348576).
- Jackendoff y Lerdahl (2006), «The capacity for music: What is it, and what's special about it?» (*Cognition*): el artículo existe y es citado por Martins et al. 2017, pero no pude leerlo. Su tesis de que la jerarquía (agrupación, metro, reducciones) es lo específico de la capacidad musical **no está verificada aquí**.
- **Modelo de tensión de Lerdahl** (TPS, 2001; Lerdahl y Krumhansl, *Music Perception* 24(4):329–366, 2007) — [Zenodo](https://zenodo.org/records/887020/files/11799349_Modeling_Musical_Tension.pdf):
  - Tiene cuatro componentes: (1) el árbol prolongacional; (2) el espacio tonal y sus distancias; (3) la disonancia de superficie; (4) las atracciones de la conducción de voces. Cada evento tensa o relaja respecto de otro en cada nivel del árbol.
  - Definiciones formales, tal como las conozco de TPS (no verificadas línea a línea en esta búsqueda):
    - distancia entre acordes: δ(x→y) = i + j + k, donde *i* son los pasos de región en el círculo de quintas, *j* los pasos de fundamental en el círculo de quintas y *k* las clases de altura distintivas en el espacio básico;
    - tensión jerárquica: T_jer(e) = δ(e, cabeza prolongacional de e) + T_jer(cabeza), es decir, la tensión se **hereda** por el árbol;
    - tensión total = jerárquica + disonancia de superficie;
    - atracción melódica: α = (s₂/s₁)·(1/n²), con *s* la estabilidad de las alturas y *n* los semitonos.
  - Solo trata la tensión tonal y deja fuera las demás.
- **[APOYADO]** La mayoría de los estudios posteriores confirman que el modelo predice bien la tensión armónica — [Navarro-Cáceres et al., *Entropy* 2020](https://www.mdpi.com/1099-4300/22/11/1291). Una tesis de 2017 halló que sus valores de tensión añadida necesitan ajustes — [Henry, York 2017](https://yorkspace.library.yorku.ca/xmlui/bitstream/10315/33626/2/Henry_Deborah_L_2017_PhD.pdf). La versión automática en el Tonal Interval Space se comparó con Lerdahl y con MorpheuS en 12 progresiones — [Entropy 2020](https://www.mdpi.com/1099-4300/22/11/1291).
- **[APOYADO]** Farbood (2012), «A Parametric, Temporal Model of Musical Tension» (*Music Perception* 29(4):387–428): un modelo dinámico de la tensión a partir de la dinámica, el tempo, la densidad de ataques, la tensión armónica y la altura melódica. Probaron modelos lineales y no lineales con un experimento web y respuestas continuas en laboratorio, con alta correlación con los datos — [PDF NYU](https://bpb-us-e1.wpmucdn.com/wp.nyu.edu/dist/f/11865/files/2020/08/Farbood_2012_Musical_Tension.pdf); [Farbood y Upham 2013](https://www.frontiersin.org/articles/10.3389/fpsyg.2013.00998/pdf).

### Inferences
- **[APOYADO → aplicable]** Con el cifrado del `plan.toml` y las alturas de la partitura, **la curva de tensión de Lerdahl y la de Farbood se pueden calcular sobre nuestras obras**. Que predigan la tensión percibida está razonablemente probado. Que una forma de curva u otra indique calidad **no** lo está.
- **[ESPECULATIVO]** La herencia de la tensión por el árbol formaliza la intuición del proyecto «superficie quieta, estructura activa»: una obra puede tener poca disonancia de superficie y aun así una tensión jerárquica que sube y baja con amplitud. Las dos componentes se pueden medir por separado.
- **[ESPECULATIVO]** La hipótesis «el oyente valora la buena formación en varios niveles» no tiene prueba directa: lo probado es que la jerarquía se **procesa**, no que se **valore**.

### Gaps
- Contraevidencia conocida, de memoria y **sin verificar en esta búsqueda**:
  - Cook (1987): los oyentes son poco sensibles al cierre tonal a gran escala;
  - Tillmann y Bigand (2004): pesa más la estructura local que la global.

  Hay que comprobarlos antes de apoyar un evaluador en la jerarquía global.
- No encontré ningún estudio que relacione la **forma de la curva de tensión** (arco, lugar del clímax, resolución final) con juicios de calidad o de preferencia entre piezas.

## 3. Teoría de la resonancia neuronal, redes de osciladores de frecuencia gradual, entrenamiento rítmico, *groove* y codificación predictiva

### Takeaway
La resonancia neuronal explica con una sola ecuación de osciladores acoplados el orden de las consonancias y la jerarquía tonal (r² ≈ 0,77–0,90 frente a los perfiles de sondeo). En ritmo, el *groove* sigue una U invertida con la síncopa: un nivel intermedio da más ganas de moverse y más placer. Las dos cosas están **apoyadas** para fenómenos locales o de pocos segundos. Ninguna se ha extendido a juzgar la calidad de una obra.

### Cited Findings
- **Forma canónica** (Large, Kim, Flaig, Bharucha y Krumhansl, «A Neurodynamic Account of Musical Tonality», *Music Perception* 33(3):319–331, 2016, ecuación 1). Dos poblaciones oscilatorias acopladas, con z complejo (amplitud y fase):
  `dz₁/dt = z₁(α + iω₁ + β₁|z₁|² + εβ₂|z₁|⁴ + …) + c·ε^((k+m−2)/2)·z₂^k·z̄₁^(m−1)`, y la simétrica para z₂.
  - α gobierna la bifurcación: α > 0 da oscilación espontánea y α < 0, amortiguada;
  - β, la no linealidad intrínseca; c, el acoplamiento; ε ≪ 1, que la interacción es débil;
  - k:m, la razón entera en que los osciladores se enclavan (*mode-lock*).

  Las regiones de resonancia (lenguas de Arnold) son más anchas para razones simples (3:2) que para complejas (15:8): **las razones pequeñas tienen más estabilidad dinámica** — [PDF del laboratorio](https://musicdynamicslab.media.uconn.edu/wp-content/uploads/sites/433/2013/12/Large20161.pdf).
- **Predicción de la estabilidad tonal**, del mismo artículo:
  - Fórmula cerrada con un solo parámetro: estabilidad ∝ **ε^((k+m−2)/2)**, donde k:m es la razón entera más simple que aproxima el intervalo con la tónica, y los tonos que no suenan valen 0.
  - En el modo mayor (Large 2010) supera a los modelos psicoacústicos que probó Krumhansl (1990). En el menor, **r² = 0,77** (ε = 0,85).
  - En 10 ragas indostánicos (datos de Castellano et al. 1984) correlaciona con los juicios de estabilidad: media **r² = 0,90** (mín. 0,84, máx. 0,93); las duraciones de los tonos solo llegan a r² = 0,84 (t(9) = 2,68, p = 0,03).
  - En oyentes indios el modelo supera a las duraciones (0,90 frente a 0,83). En occidentales no hay diferencia significativa (0,84 frente a 0,80; p = 0,17).
  - Como predictor rival usan la armonicidad de Gill y Purves, (k + m − 1)/(km).
  - Shapira Lots y Stone (2008) ya mostraron que la **anchura de las regiones de resonancia predice el orden clásico de las consonancias**.
- **«Musical neurodynamics»** (Harding, Kim, Demos, Roman, Tichko, Palmer y Large, *Nature Reviews Neuroscience* 26(5):293, 2025, perspectiva; DOI 10.1038/s41583-025-00915-4):
  - La teoría de la resonancia neuronal (NRT) sostiene que anticipamos los eventos musicales **no mediante modelos predictivos**, sino porque la dinámica del cerebro y el cuerpo encarna físicamente la estructura musical.
  - Sus principios: resonancia, estabilidad, sintonización (*attunement*) y anticipación fuerte (*strong anticipation*). Se presenta como alternativa a las teorías basadas en la predicción y la expectativa aprendida.
  - Las aplicaciones (terapia, educación, IA) son **propuestas**, no resultados.

  Fuentes: [ScienceDaily](https://www.sciencedaily.com/releases/2025/05/250506170920.htm); [UConn Today](https://today.uconn.edu/2025/05/this-is-your-brain-on-music-groundbreaking-uconn-led-study-shows-how-the-brain-keeps-the-beat/). Solo vi notas de prensa: el artículo es de pago.
- Hay código de modelo neurodinámico de tonalidad en el laboratorio (red de osciladores de frecuencia gradual, GrFNN) — [UConn Music Dynamics Lab](https://musicdynamicslab.uconn.edu/?p=1781).
- **[APOYADO] *Groove* en U invertida**:
  - Witek, Clarke, Wallentin, Kringelbach y Vuust (*PLoS ONE* 9(4):e94446, 2014; corrección en 2015): encuesta web con cortes de batería de funk de síncopa variable. La **síncopa intermedia** da más ganas de moverse y más placer, sobre todo en quienes disfrutan bailando. La entropía del audio predice poco — [PMC3989225](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3989225/); [Birmingham](https://research.birmingham.ac.uk/en/publications/syncopation-body-movement-and-pleasure-in-groove-music/).
  - Matthews, Witek, Heggli, Penhune y Vuust (*PLoS ONE* 14(1):e0204539, 2019): U invertida para la complejidad **rítmica**. Para la armónica no está clara: la complejidad baja y la media se valoran igual. La formación musical acentúa el efecto. El preprint lo enmarca en expectativas rítmicas y armónicas (codificación predictiva) — [PMC6328141](https://pmc.ncbi.nlm.nih.gov/articles/PMC6328141); [bioRxiv](https://www.biorxiv.org/content/10.1101/415372v1.full.pdf+html).
  - Una réplica de 2022 encuentra la misma U invertida con el ritmo — [PMC9119456](https://pmc.ncbi.nlm.nih.gov/articles/PMC9119456).
- **[APOYADO] Expectativa y placer**: Cheung et al. (*Current Biology* 29(23), 2019) cuantificaron con aprendizaje automático la incertidumbre y la sorpresa de unos 80 000 acordes del Billboard.
  - El placer depende de su **interacción**: agrada más la sorpresa alta con incertidumbre baja, o al revés.
  - La amígdala, el hipocampo y la corteza auditiva reflejan esa interacción; el núcleo accumbens solo refleja la incertidumbre.

  Fuentes: [PubMed 31708393](https://pubmed.ncbi.nlm.nih.gov/31708393/); [Max Planck](https://www.mpg.de/14119325/the-science-of-a-billboard-hit-song?c=2249).

### Inferences
- **[ESPECULATIVO]** La NRT y la codificación predictiva (Vuust) chocan en el mecanismo, resonancia frente a predicción aprendida, pero coinciden en lo funcional: hay estabilidad y desviación medida respecto de ella. Para un evaluador simbólico se pueden traducir las dos a «estabilidad del marco» (tónica, metro) más «desviaciones dosificadas».
- **[ESPECULATIVO]** La U invertida del *groove* y la interacción incertidumbre × sorpresa de Cheung son la misma forma que la «banda» del proyecto (entre el LLM, que lo varía todo, y el compositor menor, que repite): **un óptimo intermedio, no un máximo**. Toda métrica candidata debe evaluarse como distancia a una banda, no como «más es mejor».
- Las pruebas del *groove* son con baterías de funk y encuestas web: trasladarlas a un vals o una tarantela de cámara es plausible; a un nocturno lento, poco.

### Gaps
- No pude leer «Musical neurodynamics» (2025) entero: sus fórmulas y si proponen alguna medida de valor estético quedan sin verificar.
- No busqué el modelo de codificación predictiva de la música (Vuust et al., *Nature Reviews Neuroscience* 2022) ni el de Gold et al. (2019, aprendizaje y placer): son de la familia de la expectativa y conviene cruzarlos con el informe del otro investigador.
- No encontré estudios que apliquen redes GrFNN a partituras para evaluar la calidad.

## 4. Matemática psicoacústica de la consonancia: ¿explica algo más que el agrado sensorial local?

### Takeaway
La consonancia simultánea es **compuesta**: interferencia entre parciales (aspereza), armonicidad o periodicidad, y familiaridad cultural (Harrison y Pearce 2020). Además depende del timbre (Marjieh et al. 2024). Explica bien el agrado de acordes aislados y la frecuencia de los acordes en los corpus, pero no la coherencia ni la belleza de una obra: es una variable **local**.

### Cited Findings
- **[PROBADO/APOYADO]** Harrison y Pearce (2020), «Simultaneous consonance in music perception and composition», *Psychological Review* 127(2):216–244 (DOI 10.1037/rev0000169):
  - reanalizan cuatro estudios conductuales (más de 500 participantes) y modelan tres corpus occidentales (más de 100 000 composiciones);
  - concluyen que la consonancia es un fenómeno compuesto de **interferencia, periodicidad/armonicidad y familiaridad cultural**, en contra del consenso de que la armonicidad lo explicaba casi todo;
  - proponen un modelo compuesto y otro de familiaridad basado en corpus, y publican el paquete de R **`incon`**, con 15 modelos más (entre ellos los clásicos de aspereza: Hutchinson–Knopoff, Sethares y Vassilakis).

  Fuentes: [PMC7032667](https://pmc.ncbi.nlm.nih.gov/articles/PMC7032667); [Cambridge](https://cms.mus.cam.ac.uk/publications/harrison-pearce-simultaneous-consonance/).
- Formulación habitual de la aspereza de Plomp–Levelt, en la parametrización de Sethares (1993), que es estándar y está implementada en `incon` (fórmula no verificada línea a línea aquí). Para dos parciales:
  `d(f₁,f₂,a₁,a₂) = a₁a₂·[e^(−b₁·s·Δf) − e^(−b₂·s·Δf)]`, con `s = d*/(s₁·min(f₁,f₂) + s₂)`, b₁ ≈ 3,5, b₂ ≈ 5,75, d* ≈ 0,24, s₁ ≈ 0,021, s₂ ≈ 19.

  La disonancia de un acorde es la suma sobre todos los pares de parciales. Su consecuencia: **la consonancia depende del espectro (timbre)**, que es la base de la idea de Sethares de ajustar la afinación al timbre — [modelos en `incon`, Harrison y Pearce 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7032667).
- **[APOYADO]** Marjieh, Harrison, Lee, Deligiannaki y Jacoby (*Nature Communications* 15:1482, 2024): 235 440 juicios de participantes de EE. UU. y Corea del Sur. Cambiar el timbre **reconfigura las preferencias armónicas**, hasta preferir intervalos inarmónicos. El modelo actualizado combina el agrado de la armonicidad, el desagrado de los batidos rápidos y el agrado de los lentos. Proponen que esto explica escalas como el *slendro* del gamelán — [Nature Communications](https://www.nature.com/articles/s41467-024-45812-z.pdf); [PMC11258268](https://pmc.ncbi.nlm.nih.gov/articles/PMC11258268).
- Large et al. (2016) recuerdan que la consonancia correlaciona **poco** con la estabilidad tonal en contexto mayor, y que una misma sonoridad es consonante o disonante según su lugar en la música. Consonancia y estabilidad son, pues, constructos distintos — [Large et al. 2016](https://musicdynamicslab.media.uconn.edu/wp-content/uploads/sites/433/2013/12/Large20161.pdf).

### Inferences
- **[PROBADO]** Estos modelos miden el agrado sensorial **local** de una sonoridad. Para la calidad de una obra breve solo sirven como **perfil** de disonancia en el tiempo (preparación y resolución) o como alarma de sonoridades ásperas sin función. La componente de familiaridad cultural de Harrison y Pearce es ya un modelo estadístico de corpus, de la familia de la expectativa.
- **[ESPECULATIVO]** Para la cuerda y el piano del proyecto, la aspereza depende del timbre que se renderiza (Sonatina, SWAM). Un modelo de consonancia calculado sobre la partitura con espectros armónicos genéricos es una aproximación.

### Gaps
- No encontré trabajos que relacionen perfiles de consonancia de piezas enteras con juicios de calidad o de preferencia entre obras.
- No verifiqué los pesos concretos del modelo compuesto de Harrison y Pearce.

## 5. ¿Hay alguna propuesta que integre jerarquía, expectativa y resonancia en una sola medida cuantitativa del valor musical?

### Takeaway
**No encontré ninguna** teoría publicada que combine las tres en una medida de valor. Hay piezas parciales: la tensión jerárquica (Lerdahl), la jerarquía que predice expectativas (Herff 2021), la expectativa que predice el placer (Cheung 2019), la resonancia que predice la estabilidad (Large 2016) y las U invertidas (Witek 2014, Matthews 2019). Y la NRT de 2025 **rechaza** explícitamente el marco predictivo, así que una síntesis es por ahora una propuesta.

### Cited Findings
- La NRT se presenta como alternativa a las teorías de predicción y expectativa aprendida, no como complemento — [ScienceDaily 2025](https://www.sciencedaily.com/releases/2025/05/250506170920.htm).
- Herff et al. (2021) unen jerarquía y expectativa: las predicciones de cierre de una gramática aportan sobre las de bigramas, incluida su interacción (β = 0,17) — [eScholarship](https://escholarship.org/content/qt9w44g4x1/qt9w44g4x1_noSplash_a4af1633fc409e5a5cecee04a798559e.pdf).
- Lerdahl y Krumhansl (2007) unen jerarquía (árbol), espacio tonal (distancias) y disonancia de superficie en una sola curva de tensión. Es lo más cercano a una síntesis cuantitativa, pero mide tensión, no valor — [Zenodo](https://zenodo.org/records/887020/files/11799349_Modeling_Musical_Tension.pdf).
- Cheung et al. (2019) dan la única función de placer de grano fino con datos: el placer depende de incertidumbre × sorpresa — [PubMed](https://pubmed.ncbi.nlm.nih.gov/31708393/).

### Inferences — propuestas para el evaluador del proyecto
Todas son **[PROPUESTA AUDAZ, NO PROBADA]**. Se calculan sobre la partitura y el `plan.toml`, y deben validarse frente a la escala Bradley–Terry con obras reales y jueces no-Claude, y pasar el examen fijo, antes de convertirse en avisos.
1. **Ganancia jerárquica (MDL).** Definición: G = [−log P_bigrama(cifrado) + log P_gramática(cifrado)] / n.º de acordes, con P_gramática la verosimilitud de una gramática de tipo Rohrmeier 2011 sobre el cifrado del plan. Hipótesis: el maestro tiene más ganancia jerárquica que el compositor menor (cuyas progresiones son cadenas locales de catálogo) y que el LLM (cuyas sorpresas no se dejan anidar). Apoyo indirecto: en Herff 2021 la jerarquía aporta sobre los bigramas.
2. **Tensión profunda frente a tensión de superficie.** Con Lerdahl, separar T_jer (heredada por el árbol) de T_sup (disonancia de superficie y atracciones), y definir R = varianza de T_jer / varianza de T_sup. Hipótesis: el maestro tiene R alto («superficie quieta, estructura activa», como ya mide el proyecto); el LLM, R bajo (superficie muy activa); el menor, las dos varianzas bajas. Es una predicción falsable con el corpus de maestros del proyecto.
3. **Arco de tensión con un óptimo intermedio.** Medir la amplitud de la curva de Lerdahl o Farbood, el lugar de su máximo (relacionado con la «cima reservada» que ya tiene el proyecto) y la caída final. Evaluar como distancia a la **banda** de los maestros del mismo carácter, no como valor máximo, siguiendo la U invertida de Witek y Matthews.
4. **Sorpresa colocada (Cheung jerárquico).** Proporción de eventos de sorpresa alta (según un modelo de expectativa) que caen en contextos de incertidumbre baja, ponderada por el nivel del árbol (mejor en cabezas prolongacionales profundas que en la superficie). Hipótesis: el maestro concentra sus sorpresas en pocos lugares estructuralmente importantes; el LLM las reparte.
5. **Estabilidad resonante del marco.** Con la fórmula de Large, estabilidad ∝ ε^((k+m−2)/2) para cada altura frente a la tónica local, calcular la estabilidad media de las notas en tiempo fuerte y en cadencia frente a las de tiempo débil. Hipótesis: el maestro tiene un contraste estable/inestable alineado con el metro y la forma. Es barato, pero muy probablemente redundante con los avisos actuales de apoyaturas y sensible.
6. **Unificación propuesta**, el «valor» como desviación dosificada de un marco estable en varios niveles:
   `V = Σ_niveles w_ℓ · U(D_ℓ)`
   - D_ℓ es la desviación respecto de la expectativa en el nivel ℓ (superficie, frase, sección): sorpresa en bits o tensión de Lerdahl;
   - U es una función en U invertida, con su óptimo estimado de los maestros del mismo carácter;
   - la estabilidad resonante (Large) define el marco respecto del que se mide la desviación.

   Es solo un esquema conceptual: no hay datos para los pesos w_ℓ.
- **Advertencia con datos del propio proyecto** (no de la literatura): los jueces Claude no distinguen calidad de procedencia, y la superficie del maestro se invierte frente al compositor menor. Cualquiera de estas medidas puede volver a separar «maestro frente a LLM» sin ordenar la calidad. Hay que probarlas en el par difícil, **maestro frente a compositor menor**, desde el principio.

### Gaps
- No encontré ninguna teoría publicada que combine jerarquía, expectativa y resonancia en una medida de valor, ni aplicaciones de estas teorías para **ordenar obras por calidad**. Lo más cercano son los modelos de tensión (Lerdahl, Farbood) y la interacción incertidumbre × sorpresa (Cheung), que predicen tensión o placer momento a momento, no el valor de la obra.
- No hay árboles analíticos anotados de música de cámara clásica comparables al banco de jazz de Harasim. Para validar las propuestas 1, 2 y 4 haría falta un analizador de cifrados con gramática propia.
