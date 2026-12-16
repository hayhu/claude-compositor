# Aprendizaje de preferencias por pares y fuentes de verdad sobre calidad musical sin pruebas de escucha propias

Notas de investigación (16-12-2026). Tienen 4 apartados: (1) estadística de comparaciones por pares; (2) indicadores públicos de popularidad del repertorio clásico; (3) conjuntos de datos publicados con valoraciones o preferencias humanas; (4) fuentes de «versión A mejor que versión B». Cada hecho lleva su fuente. Lo que no pude comprobar en esta sesión está en «Lagunas». Los cálculos propios están marcados como inferencias.

---

## 1. Estadística de comparaciones por pares (Bradley–Terry, Thurstone, Elo/TrueSkill, muestreo activo, IC, sesgos del juez, cuántas comparaciones hacen falta)

### Conclusión
Bradley–Terry (BT), ajustado de una vez por máxima verosimilitud y con intervalos por bootstrap, es hoy el estándar de las «arenas» (LLM y música). Sustituyó al Elo en línea porque este depende del orden de las partidas. Thurstone–Mosteller solo cambia la función de enlace (probit en vez de logit). Las extensiones de BT ya contemplan la ventaja de posición («ventaja de campo»), los empates y las covariables. El sesgo de posición de los jueces LLM es real y depende del juez y de la tarea. Para distinguir dos piezas con un efecto modesto (60/40) hacen falta del orden de 200 juicios independientes.

### Hallazgos citados
- **Modelo y algoritmo.** Hunter (2004), «MM algorithms for generalized Bradley-Terry models» (*Ann. Statist.* 32(1), 384–406), da algoritmos MM de máxima verosimilitud para una clase amplia de generalizaciones de BT, con condiciones suficientes de convergencia. Para el BT básico, el algoritmo equivale al de Zermelo. Las generalizaciones incluyen ventaja de campo, empates y comparaciones múltiples — [Hunter 2004, Project Euclid](https://projecteuclid.org/journals/annals-of-statistics/volume-32/issue-1/MM-algorithms-for-generalized-Bradley-Terry-models/10.1214/aos/1079120141.full); [ficha PSU](https://pure.psu.edu/en/publications/mm-algorithms-for-generalized-bradley-terry-models/)
- **BT frente a Thurstone.** BT es el modelo de enlace logístico; Thurstone–Mosteller usa la función de distribución normal estándar. Los dos difieren sobre todo en el enlace. La revisión trata también los datos dependientes, por ejemplo los mismos jueces repetidos — [Cattelan, «Models for Paired Comparison Data: A Review with Emphasis on Dependent Data», arXiv 1210.1016](https://arxiv.org/pdf/1210.1016)
- **Existencia del estimador.** El estimador de máxima verosimilitud de BT puede no existir si el grafo de comparaciones no está fuertemente conectado. Hay un trabajo específico sobre esta condición y sus extensiones — [arXiv math/0412232](https://arxiv.org/pdf/math/0412232)
- **Diseño óptimo.** En un BT sin estructura, el diseño que maximiza el determinante de la matriz de información exige que cada par se compare al menos una vez. Es un resultado de optimalidad de la información, no un cálculo de potencia — [«The many routes to the ubiquitous Bradley-Terry model», arXiv 2312.13619](https://arxiv.org/pdf/2312.13619)
- **Prueba de hipótesis minimax para BTL.** Hay teoría reciente sobre cuántas comparaciones hacen falta para contrastar si los datos siguen BTL — [arXiv 2410.08360](https://arxiv.org/pdf/2410.08360)
- **Chatbot Arena (Chiang et al., ICML 2024).** Repitieron 213 576 votos históricos para calcular coeficientes BT con intervalos de confianza, con y sin corrección por multiplicidad. En simulación, la cobertura de los intervalos se ajusta al nivel nominal, y los intervalos se ensanchan al aumentar el número de modelos. Su muestreador elige activamente qué par mostrar, a veces con gran mejora de eficiencia frente al muestreo aleatorio. Una reseña de terceros lo resume como «favorecer los pares con más incertidumbre, en proporción a la reducción del IC» — [Chiang et al., arXiv 2403.04132](https://arxiv.org/abs/2403.04132); [reseña Liner](https://liner.com/review/chatbot-arena-open-platform-for-evaluating-llms-by-human-preference)
- **Del Elo al BT.** En diciembre de 2023, LMSYS sustituyó el Elo en línea por BT, con valoraciones «mucho más estables». Antes muestreaba Elo de 1000 permutaciones del orden de las partidas. Con BT, las puntuaciones de máxima verosimilitud se remuestrean por bootstrap para obtener los IC. Las medias y los órdenes casi no cambian, pero los IC recogen mejor la varianza — [LMSYS, «Chatbot Arena: New models & Elo system update»](https://lmsys.org/blog/2023-12-07-leaderboard)
- **Por qué BT y no Elo.** El Elo en línea es sensible al orden de las comparaciones; BT ajusta una regresión logística a todos los resultados a la vez — [Evalica, arXiv 2412.11314](https://arxiv.org/html/2412.11314v1)
- **Muestreo activo en evaluación subjetiva (calidad de imagen y vídeo):**
  - Hybrid-MST, sobre BT, alterna entre la máxima ganancia de información esperada global y el árbol de expansión mínima según el presupuesto. El árbol garantiza la conexión fuerte del grafo y permite n−1 comparaciones en paralelo — [Hybrid-MST, arXiv 1810.08851](https://ar5iv.labs.arxiv.org/html/1810.08851)
  - Crowd-BT añade un término de fiabilidad por anotador, a mayor coste de cálculo — mismo artículo.
  - ASAP mejora Hybrid-MST: actualiza el posterior con todas las comparaciones y calcula la utilidad solo en un subconjunto de pares. En datos reales supera a los demás, y Crowd-BT y HR-active quedan los peores en RMSE y SROCC — [ASAP, arXiv 2004.05691](https://arxiv.org/pdf/2004.05691)
  - Un estudio de 2025 encuentra que Sort-MST da la mejor ordenación, con precisión de puntuaciones comparable a los muestreos bayesianos óptimos; reajusta BT cada n(n−1)/8 comparaciones — [«Optimal Pairwise Comparison Procedures for Subjective Evaluation», arXiv 2508.17840](https://arxiv.org/html/2508.17840v1)
  - Otras propuestas: muestreo predictivo y muestreo guiado por la incertidumbre — [arXiv 2311.03850](https://arxiv.org/pdf/2311.03850); [arXiv 2411.18372](https://arxiv.org/pdf/2411.18372); [evaluación de algoritmos, arXiv 2311.06093](https://arxiv.org/pdf/2311.06093)
- **Sesgo de posición en jueces LLM:**
  - La prueba estándar presenta el mismo par en los dos órdenes: si el juez elige el mismo ganador, es consistente; si no, hay sesgo de posición, de primacía (A) o de recencia (B). El sesgo no es azar: varía mucho según el juez y la tarea, y depende de la diferencia de calidad entre las respuestas (cuanto más parecidas, menos consistencia). Apenas se correlaciona con la longitud — [«Judging the Judges», arXiv 2406.07791](https://arxiv.org/abs/2406.07791)
  - El sesgo de posición contribuye mucho a la no transitividad de los juicios, pero no la explica entera. Alternar la posición reduce el sesgo entre un 17 % y un 44 % en los jueces fuertes. Los torneos todos contra todos con BT dan órdenes más fiables que comparar con una línea base fija — [«Investigating Non-Transitivity in LLM-as-a-Judge», arXiv 2502.14074](https://arxiv.org/html/2502.14074v3)
- **Arena de música.** Music Arena (Kim et al., NeurIPS 2025, Creative AI) usa puntuaciones de arena derivadas «normalmente» de BT y publica IC del 95 % sin detallar cómo los calcula. Empareja los sistemas al azar uniforme, entrega los dos audios a la vez para evitar el sesgo de rapidez y oculta su duración para evitar el sesgo de longitud. No publica análisis del sesgo de posición — [Music Arena, arXiv 2507.20900v2](https://arxiv.org/html/2507.20900v2)
- **Potencia (cálculo de un tercero, sin fuente primaria).** Con juicios independientes, contrastar p = 0,5 frente a p = 0,6 (bilateral, α = 0,05, potencia del 80 %) exige unas 194 comparaciones; la prueba binomial exacta, algo más. En un BT con muchos ítems hacen falta más, porque cada probabilidad del par se estima con una parte de los datos. Se recomienda simular con el diseño real — síntesis del buscador, no fuente primaria; los ingredientes están en [arXiv 1210.1016](https://arxiv.org/pdf/1210.1016)

### Inferencias
- **Cálculo propio (aproximación normal, bilateral, α = 0,05, potencia 0,8),** con n ≈ [(1,96·0,5 + 0,84·√(p(1−p)))/(p−0,5)]²:
  - p = 0,55 → ~780 juicios;
  - p = 0,60 → ~194;
  - p = 0,70 → ~47;
  - p = 0,80 → ~20.
  
  Con 16 juicios (el tamaño de los kits frente a las obras reales que cita el estado del proyecto), solo se detectan con fiabilidad preferencias del orden de 80/20 o más. Una ventaja de 4 a 12 sobre 16 (p̂ = 0,25) está en el límite: su IC del 95 % (Wilson) va aproximadamente de 0,10 a 0,49.
- **Efecto diseño.** Si los juicios se repiten con el mismo juez o el mismo par de obras, no son independientes. El tamaño efectivo es n/(1+(m−1)·ρ), con m juicios por grupo y ρ la correlación dentro del grupo. Por eso conviene modelar el juez como efecto (o bootstrap por juez y por par) y no solo por juicio. Así lo sugiere la revisión de Cattelan sobre datos dependientes.
- **El sesgo de posición se modela como la «ventaja de campo» de Hunter:** un término γ común (o uno por juez) en logit P(i gana a j) = θ_i − θ_j + γ·[i en posición A]. Encaja con el protocolo de presentar cada par en los dos órdenes que propone «Judging the Judges».
- **Términos por juez.** Crowd-BT es la versión de referencia: cada anotador tiene una probabilidad de responder con fiabilidad o al revés. Una alternativa más simple es BT con un γ y una «temperatura» por juez. El ruido de los jueces, que el proyecto ya mide en `ruido_jueces.py`, se puede convertir en ese parámetro.
- **Muestreo activo:** para pocos ítems (≤ 10 obras) y un presupuesto pequeño, el árbol de expansión mínima o ASAP basta. La ganancia de los muestreadores activos es mayor cuando hay muchos ítems y muchos pares cercanos.
- **TrueSkill** solo aporta frente a BT si hay partidas de equipos o hay que actualizar en línea. Para un ranking por lotes con bootstrap, BT es más sencillo y transparente. Es una inferencia: no encontré una comparación directa en esta sesión.

### Lagunas
- No conseguí la fuente primaria del «control de estilo» de LMSYS (BT con covariables de longitud y formato), que sería el modelo para corregir el sesgo de longitud o de superficie.
- No encontré tablas publicadas de potencia específicas de BT con efecto de juez. Lo correcto es simularlo.
- No verifiqué en esta sesión el artículo original de TrueSkill (Herbrich et al., 2006) ni una comparación TrueSkill–BT en la evaluación creativa.

---

## 2. Indicadores públicos de preferencia en el repertorio clásico (escuchas, grabaciones, IMSLP, conciertos, radio, cánones pedagógicos) y su fiabilidad

### Conclusión
Hay indicadores abundantes de *popularidad*: estadísticas de Bachtrack, el Hall of Fame de Classic FM, las páginas «populares» de IMSLP y los metadatos de Spotify. Pero miden sobre todo fama, programación y marca del compositor, y están contaminados por la influencia social. El experimento MusicLab muestra que la calidad solo determina el éxito en parte. Sirven como verdad débil a nivel de obra conocida, no para comparar piezas nuevas.

### Hallazgos citados
- **Bachtrack 2025.** La estadística anual cuenta unos 31 455 conciertos, óperas y funciones de danza; una nota de prensa da 31 445.
  - Obras de concierto más interpretadas: *Las cuatro estaciones* de Vivaldi, *La valse* de Ravel, la Séptima de Beethoven y la Novena de Dvořák. Se ve el efecto del aniversario de Ravel (150 años).
  - Compositores más interpretados: Beethoven, Mozart, Bach, Ravel y Brahms.
  - Fuentes: [PDF de Bachtrack 2025](https://cdn.bachtrack.com/files/467510-Annual%20classical%20music%20statistics%202025.pdf); [Bachtrack, enero de 2026](https://bachtrack.com/classical-music-statistics-january-2026); [Musikzeitung](https://www.musikzeitung.ch/en/?p=70489)
  - Son infografías y listas, no datos brutos descargables; el texto del PDF sale en parte ilegible. Hay ediciones anteriores, por ejemplo la [de 2023](https://cdn.bachtrack.com/files/350970-Annual%20classical%20music%20statistics%202023.pdf).
- **Classic FM Hall of Fame 2025.** Unos 90 000 votos (30.ª edición). Gana el Concierto para piano n.º 2 de Rachmaninov por tercer año (undécima vez); le siguen *The Armed Man* de Jenkins, *The Lark Ascending*, la *Fantasía sobre un tema de Tallis* y las *Variaciones Enigma*. Es una lista de 300 dominada por obras orquestales y vocales — [Global, resultados 2025](https://global.com/the-classic-fm-hall-of-fame-2025/); [Express & Star](https://www.expressandstar.com/showbiz/2025/04/21/rachmaninovs-piano-concerto-no-2-tops-classic-fm-poll-for-third-year); [Wikipedia](https://en.wikipedia.com/wiki/Classic_FM_Hall_of_Fame)
- **Otras listas de radio.** Hay listas de oyentes de emisoras públicas de EE. UU., por ejemplo el «Top 43 Listener Favorites 2025» de WCNY — [PDF de WCNY](https://www.wcny.org/wp-content/uploads/Top-43-Listener-Favorites-2025.pdf)
- **IMSLP.** El mapa del sitio enlaza los informes «Popular pages» y «Popular files» por ventana temporal (desde el inicio, último año…), descargas diarias y estadísticas de la portada; el servidor de imágenes figura fuera de línea. Según su página de noticias, hay unas 95 000 grabaciones (6-9-2026). No encontré ninguna exportación ni API de recuentos — [IMSLP:Sitemap](https://imslp.org/wiki/IMSLP:Sitemap); [IMSLP:News](https://imslp.org/wiki/IMSLP:News)
- **Spotify:**
  - No encontré un conjunto de Kaggle de clásica con recuentos de escuchas por compositor y obra. Hay un volcado grande de metadatos de Spotify en Hugging Face, con campos `playcount` y `popularity`, que incluye pistas clásicas. No comprobé su licencia ni su procedencia, que es dudosa (rastreo) — [bigdata-pw/Spotify](https://huggingface.co/datasets/bigdata-pw/Spotify/viewer/default/train)
  - La Western Sydney University tiene un conjunto de investigación con registros de radio clásica y listas de Spotify (enero–mayo de 2018), con año de nacimiento, género, lugar de actividad y popularidad en Spotify de los artistas (agosto de 2017) — [Research Data WSU](https://research-data.westernsydney.edu.au/published/009e0b50519411ecb15399911543e199)
  - Statista publica oyentes mensuales de compositores en Spotify, sin datos descargables — [Statista](https://www.statista.com/chart/amp/23793/classical-composers-on-spotify)
- **Influencia social (MusicLab, Salganik, Dodds y Watts, *Science* 2006).** Con influencia social, el mercado es más desigual e impredecible que en la condición independiente. La calidad solo determina el éxito en parte: las mejores canciones rara vez fracasan y las peores rara vez triunfan, pero cualquier otro resultado es posible — [Salganik et al., PDF](https://www.cs.toronto.edu/~bor/303s19/docs/salganik_dodds_watts.pdf); [página de MusicLab](https://www.princeton.edu/~mjs3/musiclab.shtml)
  - Matiz posterior: la impredecibilidad depende de *cómo* se usa la influencia social, no de la influencia en sí — [Abeliuk et al., arXiv 1408.1542](https://arxiv.org/pdf/1408.1542); [arXiv 1505.02469](https://arxiv.org/pdf/1505.02469)
- **Concursos como verdad.** Las hojas de puntuación del Concurso Chopin 2021 se publicaron en su web (4-11-2021) sin nota de prensa — [Slippedisc](https://slippedisc.com/?p=714603).
  - Una sola puntuación atípica puede distorsionar la estructura inferida del jurado en el Chopin 2015; no hubo sesgo sistemático por raza — [Jeon y Park, arXiv 1608.02326](https://arxiv.org/pdf/1608.02326)
  - El jurado de 2021 forma camarillas — [Broniowski, PDF](https://ujk.edu.pl/~broniows/chop21_EN.pdf)
  - En el experimento de Manturzewska (1960), jurados y expertos valoraron las mismas grabaciones de forma muy inconsistente — [PAP 2025](https://www.pap.pl/en/news/chopin-2025-jury-must-beware-cognitive-biases-psychologist)
  - Estas puntuaciones juzgan intérpretes, no obras.

### Inferencias
- **Cómo usar estos indicadores.** Como un ancla ordinal gruesa entre obras reales del mismo carácter, por ejemplo «el Adagio de la Patética frente a un adagio de Czerny». Nunca como medida de la calidad intrínseca de una pieza nueva, que no tiene fama que medir. La confusión fama → escuchas → más fama, que MusicLab demuestra, hace que a igual calidad gane la obra del compositor famoso.
- **Variable de control mínima:** comparar dentro del mismo compositor (op. 28/1 frente a op. 28/2) o del mismo género y época. Así se reduce el efecto de la marca del compositor.
- **Un indicador menos contaminado** es el número de grabaciones distintas por obra (MusicBrainz, de licencia CC0 en su núcleo; Discogs, con volcados mensuales públicos). Refleja la decisión de intérpretes profesionales de dedicar meses a una obra. Pero sigue el canon y la programación. No verifiqué en esta sesión las licencias ni la cobertura por obra (véase «Lagunas»).
- **Los cánones pedagógicos** (programas del ABRSM, Henle) dan otra señal: *aptitud didáctica más prestigio*, no gusto.

### Lagunas
- No comprobé la API de MusicBrainz ni los volcados de Discogs (licencias, cobertura de obras frente a grabaciones), ni Presto o ArkivMusic (catálogos comerciales sin API pública conocida).
- No encontré los datos brutos de Bachtrack: solo sus infografías.
- No encontré las estadísticas de la League of American Orchestras ni los programas del ABRSM en un formato descargable.
- No encontré estudios que validen la popularidad en Spotify frente al gusto a ciegas en la música clásica.

---

## 3. Conjuntos de datos publicados con valoraciones o preferencias humanas sobre música (simbólica o audio), incluida la clásica

### Conclusión
Abundan los datos de preferencia para música *generada* desde texto, casi todos de pop o de canciones y en audio: Music Arena, CMI-Pref, SongEval y MusicEval. Para la clásica de cámara o de piano hay muy poco:
- pruebas de Turing de corales de Bach, con resultados agregados y no por ítem;
- conjuntos de estímulos de psicología con valoraciones medias de agrado de fragmentos clásicos, el más útil en osf.io/p6vkg.

No encontré ningún conjunto de preferencias por pares entre piezas clásicas reales.

### Hallazgos citados
- **Music Arena** (Kim et al., NeurIPS 2025, Creative AI):
  - plataforma en vivo de texto a música; votos «A», «B», «empate» o «las dos malas»;
  - para votar hay que escuchar al menos 44 s de cada pista, y se registran los eventos de reproducción;
  - primer lote: 1420 enfrentamientos, 373 usuarios y 1051 votos (28-7 a 31-8-2025);
  - publicación mensual en Hugging Face, organización `music-arena`, con identificadores anónimos, audio y preferencias detalladas;
  - las palabras más frecuentes de las peticiones son pop, rock, bass, piano…; la clásica no se menciona;
  - el artículo no indica la licencia.
  - Fuentes: [arXiv 2507.20900v2](https://arxiv.org/html/2507.20900v2); [Hugging Face, music-arena](https://huggingface.co/music-arena)
- **CMI-RewardBench / CMI-Pref** (Ma et al., ICML 2026):
  - CMI-Pref: 4027 pares anotados por 31 expertos;
  - CMI-Pref-Pseudo: 110 000 muestras con etiquetas automáticas;
  - integra PAM, MusicEval y Music Arena;
  - modelo de recompensa CMI-RM de unos 30 M de parámetros;
  - ejes: musicalidad, alineación con el texto y con la instrucción compositiva;
  - el artículo es CC BY 4.0; los datos están en Hugging Face (`HaiwenXia/cmi-pref`, `HaiwenXia/cmi-pref-pseudo`);
  - la entrada es texto, letra y audio, no música simbólica.
  - Fuentes: [arXiv 2603.00610](https://arxiv.org/abs/2603.00610); [GitHub README](https://raw.githubusercontent.com/Haiwen-Xia/CMI-RewardBench/main/README.md); [PMLR v306](https://proceedings.mlr.press/v306/ma26am.html)
- **SongEval:**
  - más de 2399 canciones completas (más de 140 h), valoradas por 16 anotadores profesionales;
  - 5 ejes: coherencia, memorabilidad, naturalidad de la respiración y el fraseo vocal, claridad de la estructura y musicalidad global;
  - licencia CC BY-NC-SA 4.0 en el README de su kit; no confirmé la de la ficha de Hugging Face;
  - son canciones con voz, no clásica.
  - Fuentes: [arXiv 2505.10793](https://arxiv.org/html/2505.10793v1); [README](https://raw.githubusercontent.com/ASLP-lab/SongEval/main/README.md); [página](https://aslp-lab.github.io/SongEval)
- **MusicEval:** 2748 fragmentos de 31 modelos de texto a música, con más de 13 000 valoraciones de expertos (impresión musical y alineación con el texto). No encontré su licencia — [resumen en el ámbito de SongEval, arXiv 2505.10793](https://arxiv.org/pdf/2505.10793)
- **TuneJury (2026)** combina Music Arena con otras fuentes abiertas de preferencias musicales, y advierte de que su conjunto de entrenamiento se solapa con la partición de prueba de CMI-RewardBench (riesgo de fuga) — [arXiv 2606.17006](https://arxiv.org/pdf/2606.17006)
- **Prueba de Turing de corales de Bach:**
  - BachBot (Liang et al., ISMIR 2017): con 2336 participantes, los aciertos al distinguir BachBot de Bach superan el azar solo en un 1 %. La tesis de 2016 decía 721 participantes y +9 %, y la charla de 2017, +5 % — [ISMIR 2017, PDF](https://archives.ismir.net/ismir2017/paper/000156.pdf); [tesis](https://www.mlmi.eng.cam.ac.uk/files/feynman_liang_8224771_assignsubmission_file_liangfeynmanthesis.pdf)
  - DeepBach hizo una prueba de discriminación con 1272 participantes — misma fuente.
  - JS Fake Chorales: los oyentes aciertan solo un 7,3 % por encima del azar — [arXiv 2107.10388](https://arxiv.org/pdf/2107.10388v1)
  - Solo hay resultados agregados; no encontré datos por ítem descargables.
- **Fragmentos clásicos con agrado (OSF):** el proyecto osf.io/p6vkg reúne fragmentos clásicos elegidos para evitar las obras célebres. El «Set 2», de 110 ejemplos, tiene `mean_ratings_set2.csv` con valencia, energía, tensión, ira, miedo, alegría, tristeza, ternura, **belleza** y **agrado** (escala del 1 al 9), además de la emoción pretendida — [OSF p6vkg (wiki)](https://osf.io/p6vkg/wiki)
- **EMMA:** un análisis secundario usa 105 fragmentos clásicos con familiaridad y agrado (1–5); el agrado medio va de 1,85 a 3,97 — [NHSJS](https://nhsjs.com/?p=26594)
- **MUSIFEAST-17:** estímulos de muchos géneros con familiaridad del fragmento y del estilo, disfrute y emoción percibida. No confirmé dónde se alojan — [PMC12181142](https://pmc.ncbi.nlm.nih.gov/articles/PMC12181142)
- **Piano con valoraciones de profesores (audio de interpretación):** NeuroPiano empareja grabaciones de ejercicios técnicos de estudiantes con comentarios y notas de pianistas profesionales. Mide la interpretación, no la composición — [LadderSym, arXiv 2510.08580](https://arxiv.org/pdf/2510.08580)

### Inferencias
- **El más útil para el proyecto** es el CSV de osf.io/p6vkg: 110 fragmentos clásicos menos célebres, con «agrado» y «belleza» medios. Permite comprobar si un juez automático ordena el agrado humano en clásica sin el sesgo de la fama. Tiene dos límites: son fragmentos orquestales y de varios tipos, no siempre de cámara; y es audio, así que habría que transcribirlo o juzgarlo en audio.
- **Music Arena, CMI-Pref y SongEval** no sirven como verdad para la clásica, pero sí para *calibrar* un juez de audio (por ejemplo, Audiobox frente a votos humanos) y para tomar su metodología (escucha mínima, longitud oculta, BT con IC).
- **Las pruebas de Turing de Bach** dan un dato de escala: el público general distingue mal la imitación del original en un estilo muy codificado. Que el usuario no distinga las imitaciones del modelo (kit h8b) es coherente con esa literatura, y por eso no prueba la calidad.

### Lagunas
- No verifiqué en esta sesión DEAM, PMEmo ni EMOPIA. Por lo que sé, son de pop o de piano pop y aportan emoción (valencia y activación), no agrado ni calidad. Habría que confirmar tamaños y licencias antes de citarlos.
- No encontré MusicCaps con valoraciones de calidad, ni «PIAST», en esta sesión.
- No encontré resultados por ítem de pruebas de escucha de música simbólica clásica (DeepBach, Music Transformer, etc.) publicados como datos.
- No confirmé las licencias de Music Arena, MusicEval y CMI-Pref en sus fichas de Hugging Face.

---

## 4. Versiones con orden de calidad conocido (bocetos frente a la versión final, revisiones del compositor, ejercicios corregidos, concursos)

### Conclusión
No existe un conjunto listo de pares «versión A mejor que versión B» de música clásica. Sí hay material primario para construirlo:
- ediciones digitales de bocetos de Beethoven en MEI (Beethovens Werkstatt);
- obras de cámara revisadas por su autor con las dos versiones publicadas, como el Trío op. 8 de Brahms (1854 y 1889), ambas en IMSLP;
- un corpus de armonía de manual con análisis «correctos» (Kostka–Payne), sin trabajos de alumnos calificados.

La «verdad» de que la revisión es mejor es un supuesto musicológico, no un dato medido: hay estudiosos que defienden la versión original.

### Hallazgos citados
- **Beethovens Werkstatt** (Akademie der Wissenschaften Mainz, Beethoven-Haus Bonn y Paderborn):
  - combina crítica genética y edición digital; módulos de sistemas de variantes, arreglos, ediciones de cuadernos de bocetos y una triple edición de las *Variaciones Diabelli*;
  - todo se codifica en MEI con herramientas Edirom, con un modelo MEI para los procesos genéticos (en GitHub); las herramientas son de código abierto;
  - una ficha de repositorio indica MEI XML y SVG en acceso abierto, con menos de 1000 elementos;
  - primera edición digital completa de un cuaderno de bocetos: el «Notirungsbuch K» (primavera de 1823). Las fechas de publicación difieren entre fuentes (nota de abril de 2026 frente a una ficha del 9-10-2026).
  - Fuentes: [descripción del proyecto, ADW Mainz](https://www.adwmainz.de/en/projects/beethovens-werkstatt-genetische-textkritik-und-digitale-musikedition/description.html); [MEI, proyecto Beethoven](https://music-encoding.org/projects/beethoven.html); [musoW](https://projects.dharc.unibo.it/musow/view-1635268063-596594); [Beethoven-Haus](https://www.beethoven.de/en/g/beethovens-werkstatt); [Kepper y Münzmay, Open Data, Zenodo 7715388](https://zenodo.org/records/7715388)
- **Brahms, Trío con piano n.º 1, op. 8:**
  - es la única obra de Brahms que sobrevive en dos versiones publicadas (1854; revisión de 1889, publicada en 1891); casi siempre se toca la revisada;
  - la revisión cambia tanto que puede verse como un «cuarto trío»; Henle imprime la versión original en apéndice para comparar.
  - Estudios comparativos: Moseley, «Reforming Johannes» (*JRMA*); la tesis de Müller (UCLA), que *reivindica* la versión de 1854; y la tesis de Yim (City, Londres).
  - Las dos versiones están en IMSLP (dominio público).
  - Fuentes: [Wikipedia](https://en.wikipedia.org/wiki/Piano_Trio_No._1_(Brahms)); [IMSLP op. 8](https://imslp.org/wiki/Piano_Trio_No.1,_Op.8_(Brahms,_Johannes)); [Moseley, Cambridge](https://cambridge.org/core/journals/journal-of-the-royal-musical-association/article/reforming-johannes-brahms-kreisler-junior-and-the-piano-trio-in-b-op-8/8F43CFB43AF39207E23727DB58BC105F); [Müller, eScholarship](https://escholarship.org/uc/item/3bj7r828); [Yim, City](https://openaccess.city.ac.uk/id/eprint/15123); [Henle, prefacio](https://www.henle.de/media/33/e7/06/1697725918/9245-1697725918-sync.pdf)
- **Ejercicios de armonía corregidos:**
  - No encontré un conjunto público de ejercicios de alumnos con nota del profesor.
  - El corpus Kostka–Payne (MIDI, con los análisis en números romanos del manual del profesor) da respuestas de referencia, no trabajos calificados — [musoW, Kostka-Payne](https://projects.dharc.unibo.it/musow/view-1645706080-3971267)
  - Harmonia corrige automáticamente (quintas paralelas, cifrados…), pero no publica sus datos — [Frontiers 2018](https://www.frontiersin.org/article/10.3389/fdigh.2018.00016/full)
  - El MIT OCW publica una tabla de errores típicos con penalizaciones — [MIT 21M.301, tabla de errores](https://www.ocw.mit.edu/courses/21m-301-harmony-and-counterpoint-i-spring-2005/497b8324ab958f3470f6cf91de531114_errors_table_sim.pdf)
- **Concursos:** las puntuaciones publicadas (Chopin 2015 y 2021) valoran intérpretes, y los jurados muestran camarillas y valores atípicos (véase el apartado 2) — [arXiv 1608.02326](https://arxiv.org/pdf/1608.02326)

### Inferencias
- **Banco «FLIP/STAY» con verdad musicológica.** Los pares versión original–revisión de una misma obra de cámara o de piano sirven como pares de verdad *débil*: el compositor maduro prefirió B. Además, controlan el estilo, la plantilla y el material temático, es decir, aíslan el oficio. Candidatos que conozco (fuentes no verificadas en esta sesión):
  - Brahms, op. 8;
  - Schumann, Sinfonía n.º 4, *Estudios sinfónicos* y op. 5 (con versiones en IMSLP);
  - Chopin, variantes de las ediciones;
  - Bruckner, sinfonías en varias versiones (orquestales, no de cámara).

  Hay que tratarlos como verdad de una sola persona, el compositor, y no darles un peso absoluto: la reivindicación de 1854 por Müller muestra que hay desacuerdo experto.
- **Los bocetos de Beethoven frente a la versión final** son la fuente más limpia de «borrador frente a obra». Pero los bocetos son fragmentarios (una sola línea, incompletos): servirían para jueces de melodía o de forma, no de textura de cámara.
- **Fabricar la verdad por degradación** es la práctica más viable y ya está en el método del proyecto (banco FLIP/STAY): estropear de forma controlada obras reales (bajo clavado, repetición literal, cadencia trivial). Con la lista de errores del MIT o de Kostka–Payne como taxonomía, las degradaciones serían de errores reconocidos por la pedagogía.

### Lagunas
- No encontré un conjunto público de pares de versiones ya alineados (MusicXML o kern) para Brahms, Schumann o Bruckner. Habría que transcribirlos o buscar codificaciones en DCML, KernScores u OpenScore.
- No verifiqué la descarga concreta de los MEI de Beethovens Werkstatt (repositorio y licencia exacta).
- No encontré corpus de ejercicios de conservatorio con calificaciones, ni puntuaciones de concursos de *composición* publicadas por obra.
