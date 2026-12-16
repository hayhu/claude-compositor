# Distintividad óptima, atipicidad y techo de predictibilidad del éxito cultural (para trasladar a la música)

Notas de investigación (16-12-2026). Lo «establecido» va en *Cited Findings*; lo deducido o especulativo, en
*Inferences*. Textos completos leídos: Askin y Mauskapf 2017 (ASR), Martin et al. 2016 (WWW), Ashok, Feng y Choi
2013 (EMNLP), Borowiecki y Mauri 2023 (working paper), Salganik, Dodds y Watts 2006 (Science, texto parcial).
El resto, por resúmenes, notas de prensa institucionales o catálogos: lo indico.

## 1. Distintividad óptima y atipicidad: cómo se midió la tipicidad y con qué tamaño de efecto

### Takeaway
El resultado se repite en canciones, letras, ciencia y crowdfunding: el éxito está en una **diferenciación moderada
respecto de un grupo de referencia explícito** (la cohorte del año, el género, la literatura citada), no en la novedad
máxima. Pero los efectos son **pequeños** (una canción 1 DE menos típica: ~media semana más en lista; letras un 16 % más
diferenciadas: un puesto mejor), y la forma exacta (U invertida, monótona o U) depende del dominio y de la plataforma.

### Cited Findings
**Askin y Mauskapf 2017, «What Makes Popular Culture Popular?», ASR 82: 910–944** (texto completo leído):
- ~27 000 canciones del Billboard Hot 100, 1958–2016; 25 102 en los modelos de sección cruzada y 263 715
  canción-semanas en los de efectos fijos — [PDF](https://Www.Gwern.net/doc/culture/2017-askin.pdf).
- Rasgos: **11 atributos de audio de The Echo Nest** (bailabilidad, energía, «speechiness», acusticidad, valencia,
  directo, tempo, modo, tonalidad, compás…), cada uno normalizado a 0–1 y unidos en un vector por canción — [PDF](https://Www.Gwern.net/doc/culture/2017-askin.pdf).
- **Tipicidad = similitud coseno media entre la canción y todas las canciones que estuvieron en lista en las 52 semanas
  previas a su debut**, ponderando cada par por la similitud media de sus géneros principales (géneros de Discogs, 15
  categorías; la similitud entre géneros se calcula también por coseno sobre las medias de rasgos por género y año). Hay
  una versión «semanal» con las canciones en lista la semana anterior — [PDF](https://Www.Gwern.net/doc/culture/2017-askin.pdf).
- Motivo explícito de la ponderación por género: dos canciones con vectores parecidos (p. ej., country y reggae con
  pulso y acordes similares) se perciben distintas si son de géneros distintos; el grupo de comparación es la cohorte
  reciente **y** el vecindario de género — [PDF](https://Www.Gwern.net/doc/culture/2017-askin.pdf).
- Tipicidad media ≈ 0,81, 1 DE ≈ 0,06 (una canción 1 DE por debajo: 0,75) — [PDF](https://Www.Gwern.net/doc/culture/2017-askin.pdf).
- Lineal: más tipicidad → peor puesto máximo (logit ordenado), con controles de género, discográfica e historial del
  artista. Con término cuadrático: **U invertida**; las curvas de probabilidad de llegar al top 40, 20, 10, 5 y n.º 1
  tienen su máximo en la zona media de la distribución de tipicidad — [PDF](https://Www.Gwern.net/doc/culture/2017-askin.pdf).
- Longevidad (binomial negativa truncada): una canción 1 DE menos típica que la media dura ~11,5 semanas frente a ~11
  (≈ +0,5 semanas) — [PDF](https://Www.Gwern.net/doc/culture/2017-askin.pdf).
- Efectos fijos por canción: +1 DE de tipicidad semanal → baja **~0,6 puestos más por semana** (coef. lineal −10,84;
  con cuadrático, +37,98 y −32,44); solo las canciones más novedosas ganan al parecerse más a sus vecinas; los «vecinos
  sónicos» ayudan a las canciones raras — [PDF](https://Www.Gwern.net/doc/culture/2017-askin.pdf).
- Ejemplo de «diferenciación óptima»: «Come Together» (1969), tipicidad 0,66, más de 2 DE por debajo de la media de su
  año, sobre todo por energía (−1,2σ) y valencia (−1,9σ) bajas — [PDF](https://Www.Gwern.net/doc/culture/2017-askin.pdf).
- Tendencia histórica: las listas eran homogéneas al principio, más atípicas en los 70–90, y vuelven a ser más típicas
  desde 2000; las n.º 1 son en general menos típicas que el resto, pero la distancia se ha estrechado — [PDF](https://Www.Gwern.net/doc/culture/2017-askin.pdf).
- Límites que declaran: 11 rasgos son una reducción enorme; sin letras; sesgo de selección (solo canciones que ya
  entraron en lista) — [PDF](https://Www.Gwern.net/doc/culture/2017-askin.pdf).

**Berger y Packard 2018, «Are Atypical Things More Popular?», Psychological Science** (por resúmenes):
- Temas de las letras (procesamiento de lenguaje, modelos de temas); diferenciación = distancia de la composición de
  temas de la canción a la **media de su género**; 4 200 clasificaciones de 1 879 canciones — [APS](https://www.psychologicalscience.org/journals/psychological-science/0956797618759465/); [Observer](https://www.psychologicalscience.org/publications/observer/obsonline/to-climb-the-charts-write-lyrics-that-stand-out.html).
- Efecto: **un 16 % más de diferenciación ≈ un puesto mejor** en la lista — [Wharton](https://knowledge.wharton.upenn.edu/article/predicting-song-popularity/).
- Identificación dentro de la misma canción: las que entran en listas de varios géneros rinden mejor **en el género donde
  son más atípicas**; parecerse a otro género no ayuda, solo diferenciarse del propio — [Observer](https://www.psychologicalscience.org/publications/observer/obsonline/to-climb-the-charts-write-lyrics-that-stand-out.html).
- Más débil donde las letras importan menos (dance) o la diferenciación importa menos (pop); vale para los temas, no
  para el estilo de las letras — [Observer](https://www.psychologicalscience.org/publications/observer/obsonline/to-climb-the-charts-write-lyrics-that-stand-out.html).

**Uzzi, Mukherjee, Stringer y Jones 2013, «Atypical Combinations and Scientific Impact», Science 342: 468–472**
(por resumen y nota institucional):
- 17,9 millones de artículos; cada par de revistas citadas en un artículo recibe un z-score frente a redes de citas
  aleatorizadas (frecuencia observada frente a esperada); un artículo se resume por su **convencionalidad mediana** y por
  su **cola de novedad** (los pares más raros) — [Kellogg PDF](https://www.kellogg.northwestern.edu/faculty/uzzi/htm/papers/Science-2013-Uzzi-468-72.pdf); [JPIM 2015, método](https://www.kellogg.northwestern.edu/faculty/uzzi/htm/papers/Mukherjee_Uzzi_Jones_Stringer-JPIM-2015.pdf).
- Los de más impacto combinan **un núcleo muy convencional con una pequeña dosis de combinaciones inusuales**: ~el
  doble de probabilidad de ser muy citados; los equipos insertan esa novedad un 37,7 % más que los autores solos — [Kellogg Insight](https://insight.kellogg.northwestern.edu/article/a_virtuous_mix_allows_innovation_to_thrive).

**Goldberg, Hannan y Kovács 2016, «What Does It Mean to Span Cultural Boundaries?», ASR 81(2): 215–241** (por resumen):
- Separa dos dimensiones: **variedad** (cuántas categorías consume el público) y **tipicidad** (cuán típicos de su
  categoría son los objetos); >3 millones de reseñas (películas de Netflix, restaurantes de Yelp) — [Stanford GSB](https://www.gsb.stanford.edu/faculty-research/publications/what-does-it-mean-span-cultural-boundaries-variety-atypicality); [Stanford Insights](https://gsb.stanford.edu/insights/why-most-cultured-among-us-may-be-most-resistant-change).
- Los objetos que cruzan categorías sufren una penalización; los públicos que valoran la variedad pero también la
  tipicidad son los más reacios a lo atípico: **la penalización depende del público**, no solo del objeto — [Stanford Insights](https://gsb.stanford.edu/insights/why-most-cultured-among-us-may-be-most-resistant-change).

**Crowdfunding (distintividad óptima en organizaciones):**
- Taeuscher, Bouncken y Pesch 2021 (AMJ 64(1): 149–179), 28 425 campañas en 39 categorías: más distintividad → más
  financiación; la distintividad puede ser fuente de legitimidad, más aún sin otras fuentes — [Northumbria](https://researchportal.northumbria.ac.uk/en/publications/gaining-legitimacy-by-being-different-optimal-distinctiveness-in-/).
- Otro trabajo («Polarized Distinctiveness», HICSS) encuentra una **U** (o conformar mucho o distinguirse mucho), que
  depende del diseño de la plataforma — [ScholarSpace](https://scholarspace.manoa.hawaii.edu/items/1a821906-4396-40f9-9eea-8886147cd5a2).

### Inferences
- La tipicidad que funciona se mide siempre **relativa a un grupo de referencia contemporáneo y del mismo género**, como
  distancia (coseno) a sus miembros o a su centroide. Trasladado: la tipicidad de una pieza se mide frente a obras reales
  del mismo carácter y plantilla, no frente a «la música clásica».
- La forma de Uzzi (núcleo convencional + cola atípica pequeña) es la versión más cercana a nuestra «banda» («superficie
  quieta, estructura activa»): no es un punto en una escala única de distancia, sino **dos parámetros** —cuán
  convencional es lo típico de la obra y cuán rara es su parte más rara—. Es una hipótesis comprobable con nuestro
  corpus: el menor = mediana muy convencional y cola vacía; el pastiche de LLM = mediana poco convencional (varía todo);
  el maestro = mediana convencional + cola corta pero presente.
- Los tamaños de efecto entre obras que ya pasaron un filtro (lista, publicación) son pequeños: la distintividad sirve
  para **situar** una obra, no para **ordenar** finamente obras buenas.
- Goldberg et al. sugieren que la penalización de lo atípico depende del público: un juez (humano o LLM) con preferencias
  «puristas» castigará más la atipicidad que otro.

### Gaps
- No pude leer los textos completos de Berger y Packard ni de Uzzi et al.: faltan R² y los coeficientes exactos, y no
  sé si Berger y Packard probaron un término cuadrático (los resúmenes lo presentan como «más diferenciado, mejor») (el «~el
  doble» de Uzzi viene de la nota de Kellogg).
- No encontré el «Goldberg et al.» sobre tipicidad con cervezas que mencionaba la consulta; el de 2016 usa películas y
  restaurantes. No verifiqué trabajos de Zuckerman (penalización por ilegitimidad categorial, 1999) en esta tanda.

## 2. U invertida de novedad/complejidad fuera de la música y en la propia música (tests a gran escala)

### Takeaway
La U invertida aparece con frecuencia pero no siempre: en ciencia, cine y crowdfunding hay estudios monótonos, en U o en U
invertida según la medida y el resultado (ingresos, valoraciones, citas a corto o largo plazo). En música clásica, el
único estudio grande y reciente (Borowiecki y Mauri 2023) halla una relación **monótona** entre originalidad y éxito a
nivel de compositor, pero con incertidumbre en los niveles más altos, y muestra que un generador aleatorio puntúa muy
alto en originalidad: **la originalidad no basta**.

### Cited Findings
- **Simonton 1980b** («Thematic fame, melodic originality, and musical zeitgeist»): 15 618 temas de 479 compositores;
  originalidad = improbabilidad de las transiciones de dos notas en los 6 primeros sonidos; la fama del tema es una
  función en **J invertida** de la originalidad respecto del repertorio y en **J** de la originalidad respecto del
  *zeitgeist* — [Stafforini (ficha)](https://stafforini.com/works/simonton-1980-thematic-fame-melodic/); [lista de Simonton](https://simonton.faculty.ucdavis.edu/publication-lists-1980-1989/).
- **Simonton 1980a**, 5 046 temas de 10 compositores eminentes: relación **lineal positiva**, no curvilínea — [Stafforini](https://stafforini.com/works/simonton-1980-thematic-fame-melodica/).
- Réplica de 2022 (preprint arXiv 2210.12201), 428 obras románticas (Kunst der Fuge), fama = resultados de Google:
  r ≈ −0,03 (R² ≈ 0,1 %), sin U invertida; el propio análisis tiene defectos serios (regresión sin constante, R² no
  centrado) — [arXiv](https://arxiv.org/abs/2210.12201).
- **Borowiecki y Mauri 2023, «Originality, influence, and success»** (texto completo leído): 18 074 temas de 6 352
  obras de >750 compositores (Barlow y Morgenstern); base de 10 890 temas y 684 compositores con 2-gramas de notas
  transportadas, compás y tonalidad (193 rasgos); originalidad = distancia del estilo del compositor al estilo **del
  pasado** (temas de compositores muertos antes de que él cumpliera 10 años); influencia = parecido de los futuros — [PDF](https://kjb.staff.sdu.dk/pdfs/Originality,%20influence%20and%20success_KJ%20Borowiecki%20and%20C%20Mauri_May%202023.pdf).
- Éxito: seguidores en **Spotify**, índice de Murray y longitud de la entrada en Grove. +1 % de originalidad → **+9,6 %
  de seguidores en Spotify** (≈ +14 000 en un compositor de 145 000); +1 % de originalidad → +0,3 % de influencia. La
  relación es monótona, «más incierta para niveles muy altos de originalidad» — [PDF](https://kjb.staff.sdu.dk/pdfs/Originality,%20influence%20and%20success_KJ%20Borowiecki%20and%20C%20Mauri_May%202023.pdf).
- En el mismo trabajo, **composiciones generadas al azar puntúan muy alto en originalidad**; los autores concluyen que
  generar obras originales es fácil y que lo difícil es la originalidad que sobrevive a la selección — [PDF](https://kjb.staff.sdu.dk/pdfs/Originality,%20influence%20and%20success_KJ%20Borowiecki%20and%20C%20Mauri_May%202023.pdf).
- Advertencia de los autores: el número de temas de un compositor en el diccionario está muy ligado a su éxito, por eso
  lo excluyen de los controles y validan a nivel de tema — [PDF](https://kjb.staff.sdu.dk/pdfs/Originality,%20influence%20and%20success_KJ%20Borowiecki%20and%20C%20Mauri_May%202023.pdf).
- **Música, revisión de 57 estudios** (Chmiel y Schubert 2017, Psychology of Music): la U invertida de preferencia frente
  a complejidad/familiaridad sigue siendo frecuente; solo 2 estudios (3,5 %) son del todo incompatibles. Los recuentos
  posteriores difieren (p. ej., 15 con la U completa y 35 con solo una rama) — [Western Sydney](https://researchers.westernsydney.edu.au/en/publications/back-to-the-inverted-u-for-music-preference-a-review-of-the-liter/).
- **Cine**: con palabras clave de argumento de IMDb a lo largo de 70 años, los ingresos medios **suben** con la novedad
  combinatoria (sin U invertida) — [arXiv 1304.0786](https://arxiv.org/pdf/1304.0786). En cambio, con 49 835 reseñas de
  147 películas (2016), la valoración es máxima con novedad **percibida** moderada (U invertida), y la novedad «objetiva»
  no se relaciona con la valoración — [PMC (Luan y Kim)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8916683); [Cambridge JBS](https://www.jbs.cam.ac.uk/insight/2022/filmgoers-only-want-a-bit-of-novelty/).
- **Ciencia**: Wang, Veugelers y Stephan 2017 (Research Policy 46(8)), ~773 000 artículos de 2001; novedad = primeras
  combinaciones de revistas citadas. Los muy novedosos tienen más probabilidad de estar en el 1 % más citado **a largo
  plazo**, menos a corto plazo, salen en revistas de menor factor de impacto y se citan más fuera de su campo — [NBER](https://www.nber.org/papers/W22180); [NBER Digest](https://www.nber.org/digest/jun16/bias-against-novelty-science-cautionary-tale).

### Inferences
- El resultado de Borowiecki y Mauri es la versión «música clásica» de nuestra banda: la originalidad de los maestros
  correlaciona con el éxito, pero el azar (y, por analogía, el pastiche de LLM que lo varía todo) también es «original».
  El evaluador necesita, además de la distancia, una prueba de que la novedad está **organizada** (que se repite, que
  forma norma interna): lo que nuestro `idiolecto.py` intenta medir.
- Las curvas cambian según se mida la novedad «objetiva» (rasgos) o la percibida, y según el horizonte temporal: un
  evaluador de partitura mide lo objetivo, que es justo lo que menos se relaciona con la valoración en Luan y Kim.
- La J de Simonton respecto del *zeitgeist* frente a la J invertida respecto del repertorio sugiere medir la tipicidad con
  **dos referencias**: el estilo de época (donde ser distinto ayuda) y el repertorio en general (donde demasiado distinto
  perjudica).

### Gaps
- No leí el texto completo de Simonton (1980b, 1984) ni el de Chmiel y Schubert: los coeficientes y los recuentos exactos
  quedan sin verificar.
- No busqué en esta tanda moda, arte visual ni los trabajos de sorpresa/incertidumbre en acordes (Cheung et al. 2019) o
  melodías (Gold et al. 2019); otra nota de esta carpeta los cubre.

## 3. Techos de predictibilidad: cuánto del éxito explica el contenido frente a la exposición y la fama

### Takeaway
Es el resultado más sólido de todo el campo: **el contenido explica muy poca varianza del éxito entre productos que ya
pasaron un filtro**. En Twitter, el contenido solo da R² < 0,05 y el historial del emisor lo sube a 0,42–0,48, con un
techo teórico muy por debajo de 1; en el Hot 100, los 11 rasgos de audio más todos los controles explican ~5 % del puesto
máximo; en MusicLab, la influencia social hace el éxito impredecible salvo en los extremos de calidad. Nuestro |ρ| ≤ 0,2
entre maestros es lo esperable.

### Cited Findings
- **Martin, Hofman, Sharma, Anderson y Watts 2016** (WWW 2016: 683–694), tamaño de cascadas en Twitter: rasgos de
  **contenido** → R² «despreciable», < 0,05 aun añadiendo el éxito previo de la URL; rasgos básicos del usuario → ~0,2;
  con el **éxito previo del usuario** → 0,42 (todos los datos) y 0,48 (subconjunto); más rasgos no mejoran — [arXiv](https://ar5iv.arxiv.org/html/1602.01013).
- Simulaciones del mismo trabajo: con productos idénticos y conocimiento perfecto, R² ≈ 0,93–0,965; si la calidad varía un
  15 %, ≈ 0,60; con ruido en la estimación de la calidad del 20–30 %, de 0,8 a < 0,6. Concluyen que el techo real es
  parecido a lo obtenido y que en otros sistemas, con peores datos, será aún menor — [arXiv](https://ar5iv.arxiv.org/html/1602.01013).
- Hofman, Sharma y Watts 2017 (Science), «Prediction and explanation in social systems»: hay que caracterizar los límites
  teóricos de la predicción en sistemas sociales complejos — [Microsoft Research](https://www.microsoft.com/en-us/research/publication/prediction-explanation-social-systems).
- **Salganik, Dodds y Watts 2006** (Science 311: 854), MusicLab: 14 341 participantes, 48 canciones desconocidas, 8
  mundos con influencia social y 1 independiente; la influencia **aumenta la desigualdad (Gini) y la impredecibilidad**
  (diferencia de cuota entre mundos), mayor en las canciones de calidad intermedia. Calidad = cuota en el mundo
  independiente. «The best songs rarely did poorly, and the worst rarely did well» — [PDF](https://www.cs.toronto.edu/~bor/303s19/docs/salganik_dodds_watts.pdf).
- Una replicación con otro público (Salganik y Watts 2009) obtuvo resultados similares; un artículo de PLOS ONE 2015
  muestra, en contra, beneficios de la influencia social — [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC4151995); [PLOS ONE](https://www.doi.org/10.1371/journal.pone.0121934).
- **Askin y Mauskapf 2017**, modelos de MCO con rasgos de audio + historial del artista + género + discográfica +
  tonalidad y compás: **R² = 0,047** para el puesto máximo y **0,171** para las semanas en lista (N = 25 102). El modelo
  de cambio semanal llega a R² = 0,432 porque incluye las semanas en lista (decaimiento natural) — [PDF](https://Www.Gwern.net/doc/culture/2017-askin.pdf).
- En los mismos datos, el historial del artista pesa: hay «sophomore slump» (2.º y 3.er éxitos peores que el primero) y
  efecto superestrella (artistas con más de 10 éxitos previos) — [PDF](https://Www.Gwern.net/doc/culture/2017-askin.pdf).
- **Pachet y Roy 2008**, «Hit Song Science Is Not Yet a Science» (ISMIR 2008: 355–360): evaluación a gran escala que
  contradice que la popularidad pueda aprenderse con rasgos de audio conocidos — [dblp](https://dblp.org/rec/bibtex/conf/ismir/PachetR08); [Wikipedia (resumen)](https://en.wikipedia.org/wiki/Hit_Song_Science).

### Inferences
- Nuestro hallazgo (popularidad de maestros estable entre grabaciones, ρ 0,46, pero sin predictor de contenido con
  |ρ| > 0,2) encaja con el patrón de Martin et al.: la parte predecible del éxito está sobre todo en la fama acumulada
  (compositor, obra conocida, uso en medios), no en el contenido. La estabilidad entre grabaciones mide que la **obra**
  es la unidad de la fama, no que su contenido la cause.
- La regla de MusicLab («los mejores rara vez fracasan; los peores rara vez triunfan; lo demás es posible») sugiere usar
  el contenido para separar **extremos** (banda frente a fuera de banda) y renunciar a ordenar la zona media.
- Un evaluador que «predijera» la popularidad entre maestros por encima de ρ ≈ 0,2–0,3 sería sospechoso de fuga de
  información (fama del compositor, obras célebres en el entrenamiento del juez LLM).

### Gaps
- No pude leer Pachet y Roy 2008 (los PDF devolvieron 404): faltan el tamaño del conjunto y los resultados exactos.
- No tengo los valores de Gini ni de impredecibilidad de MusicLab (están en figuras, no en el texto).
- No busqué en esta tanda estudios de guiones (p. ej., Eliashberg y colaboradores) ni de patentes.

## 4. Qué rasgos de contenido sí predicen entre obras ya buenas, y con qué tamaño

### Takeaway
Entre obras ya publicadas o en lista, el contenido predice algo, pero poco, y sobre todo cuando las clases están
**separadas**: con estilo de escritura se acierta un 84 % entre novelas muy descargadas y poco descargadas, y la precisión
cae al 73,5 % cuando el umbral se estrecha. En canciones, la bailabilidad, el 4/4 y la diferenciación moderada ayudan;
la energía y la acusticidad restan; todo con efectos pequeños.

### Cited Findings
- **Ashok, Feng y Choi 2013** (EMNLP: 1753–1764), texto completo leído: novelas de Project Gutenberg, éxito = descargas;
  8 géneros, 100 novelas por género (50 + 50), autores no repetidos entre entrenamiento y prueba; con estilo (unigramas,
  categorías gramaticales, reglas sintácticas, sentimiento, conectores) se llega al **84 %** de acierto, ≥ 74 % en todos
  los géneros menos historia; también en poesía (74 %) — [ACL Anthology](https://aclanthology.org/D13-1181/).
- El acierto depende de la separación de clases (aventura, unigramas): umbrales 17/100 descargas → 84,0 %; 25/90 →
  78,4 %; 35/80 → 77,6 %; 45/70 → 76,4 %; 55/60 → **73,5 %** — [ACL Anthology](https://aclanthology.org/D13-1181/).
- Rasgos de las novelas de más éxito: más sustantivos, preposiciones, determinantes y conectores; las de menos éxito,
  más verbos y adverbios; y, contra lo esperado, **menor legibilidad** en las de más éxito. Los autores advierten que es
  correlación, no causa; lo extienden a guiones de cine (éxito = nota media en IMDb) — [ACL Anthology](https://aclanthology.org/D13-1181/); [ScienceDaily](https://www.sciencedaily.com/releases/2014/01/140106094151.htm).
- Distinguir lo muy exitoso de lo **no publicado** fue «mucho más fácil» que distinguir lo muy exitoso de lo menos exitoso
  pero publicado — [ACL Anthology](https://aclanthology.org/D13-1181/).
- **Archer y Jockers 2016** (*The Bestseller Code*): ~20 000 novelas y un «bestseller-ometer» con un 80–90 % de acierto
  declarado; sin código publicado y con críticas por su metodología y su divulgación — [Jane Friedman](https://janefriedman.com/cracking-the-bestseller-code-or-is-this-idea-just-cracked/); [Steve Laube](https://stevelaube.com/?p=12976).
- Canciones (Askin y Mauskapf): bailabilidad, directo y compás de 4/4 mejoran el puesto máximo; energía, «speechiness» y
  acusticidad lo empeoran (coeficientes estandarizados en una figura, todos pequeños dentro de R² = 0,047) — [PDF](https://Www.Gwern.net/doc/culture/2017-askin.pdf).

### Inferences
- La analogía directa con nuestro caso: «maestro frente a menor» (clases separadas) es la tarea fácil, como «publicado
  frente a no publicado»; «maestro célebre frente a maestro poco escuchado» (clases contiguas) es la difícil, como 55/60
  descargas. Es esperable que el evaluador funcione en la primera y no en la segunda.
- La legibilidad «al revés» de Ashok et al. avisa de que las reglas de buen oficio no son las que separan el éxito
  dentro de lo bueno.

### Gaps
- No encontré ningún estudio que prediga, **dentro de obras maestras**, la popularidad a partir del contenido con
  efectos grandes y replicados en ningún dominio.

## 5. ¿La banda es relativa a un género o grupo de referencia? Cómo definir ese grupo

### Takeaway
Sí: en todos los estudios con resultado positivo, la tipicidad se define frente a un grupo de referencia (cohorte de 52
semanas ponderada por género; género de la canción; literatura citada; categoría de la plataforma), y el efecto cambia
de signo o de tamaño según el género y el público. La prueba más limpia es la de Berger y Packard: la misma canción rinde
más en el género donde es más atípica.

### Cited Findings
- Askin y Mauskapf: grupo = canciones en lista las 52 semanas previas, ponderadas por la similitud entre géneros; las n.º 1
  son menos típicas en la mayor parte de los años, pero no en todos — [PDF](https://Www.Gwern.net/doc/culture/2017-askin.pdf).
- Berger y Packard: grupo = el género; parecerse a otro género no ayuda; el efecto se debilita en dance y pop — [Observer](https://www.psychologicalscience.org/publications/observer/obsonline/to-climb-the-charts-write-lyrics-that-stand-out.html).
- Goldberg, Hannan y Kovács: el castigo a lo atípico depende del tipo de público (variedad frente a tipicidad) — [Stanford Insights](https://gsb.stanford.edu/insights/why-most-cultured-among-us-may-be-most-resistant-change).
- Wang, Veugelers y Stephan: la novedad se premia más **fuera** del campo de origen que dentro — [NBER Digest](https://www.nber.org/digest/jun16/bias-against-novelty-science-cautionary-tale).
- Borowiecki y Mauri: el grupo de referencia de la originalidad es **el pasado** del compositor (cronológico), y el de la
  influencia, el futuro — [PDF](https://kjb.staff.sdu.dk/pdfs/Originality,%20influence%20and%20success_KJ%20Borowiecki%20and%20C%20Mauri_May%202023.pdf).
- Simonton 1980b: signos distintos según la referencia sea el repertorio (J invertida) o el *zeitgeist* (J) — [Stafforini](https://stafforini.com/works/simonton-1980-thematic-fame-melodic/).

### Inferences
- Para el evaluador: definir el grupo de referencia por **carácter + plantilla + época de estilo** (como ya hacen los
  avisos por carácter de método 2.3), con similitud ponderada entre grupos al estilo de Askin y Mauskapf, en lugar de un
  único centroide de todo el corpus.
- Validación propuesta, al modo de Berger y Packard: tomar una misma pieza y medir su tipicidad frente a dos grupos
  (p. ej., «lento-canto» y «vals»); la banda debería desplazarse con el grupo, y el veredicto con ella.
- Un ensayo de un solo número de distancia (coseno al centroide) no recogerá la banda: los datos de Uzzi y de Borowiecki
  apuntan a medir a la vez **tipicidad del núcleo** y **rareza de la cola**, y a controlar que la novedad no sea azar.

### Gaps
- Ningún estudio encontrado define el grupo de referencia con aprendizaje (p. ej., agrupando por similitud) en lugar de
  etiquetas de género; no hay datos sobre qué tamaño mínimo necesita el grupo para que la medida sea estable.
