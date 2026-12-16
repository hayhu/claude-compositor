# Estética computacional y predicción del éxito, la pegada y la memorabilidad desde el contenido musical

Notas de investigación (16-12-2026). Fuentes: artículos revisados por pares y preprints. Donde no pude leer el texto
completo, lo indico. Lo «establecido» va en *Cited Findings*; lo especulativo o deducido, en *Inferences*.

## 1. Medida estética de Birkhoff (orden/complejidad) y sus sucesoras: teoría de la información, compresión, progreso de compresión de Schmidhuber. ¿Hay validación empírica frente a valoraciones humanas?

### Takeaway
No encontré ninguna validación de M = O/C de Birkhoff en música frente a valoraciones humanas; los trabajos recientes la usan
precisamente porque **no** hay datos con valoraciones. La validación sólida está en la vertiente probabilística (IDyOM y
modelos de expectativa): el placer depende de una **interacción** entre incertidumbre (entropía) y sorpresa (contenido de
información), con zonas óptimas, no de un cociente orden/complejidad. La teoría de Schmidhuber sigue sin prueba con oyentes.

### Cited Findings
- Los modelos «orden–complejidad» de Birkhoff aplicados a la música (homofonía, recomendación) declaran que adoptan la medida
  objetiva tradicional por la falta de conjuntos de datos con etiquetas de valoración subjetiva, y la justifican por su
  interpretabilidad, no por su precisión predictiva — [arXiv 2304.11521](https://arxiv.org/pdf/2304.11521);
  [arXiv 2402.08300](https://arxiv.org/pdf/2402.08300).
- Eysenck halló que la medida estética debería crecer con la complejidad, no ser inversa a ella; la regularidad empírica más
  citada es la U invertida del agrado frente a la complejidad, que un cociente O/C no predice (resumen de la búsqueda sobre
  [arXiv 1707.06510](https://arxiv.org/pdf/1707.06510) y [Orr 2005](https://www.Gwern.net/doc/psychology/novelty/2005-orr.pdf)).
- Complejidad por compresión (LZ y otras cuatro medidas de teoría de la información y complejidad algorítmica): capta rasgos
  salientes del juicio humano de **complejidad** de 48 ritmos artificiales; la pericia musical modula el juicio. Valida la
  complejidad percibida, no el agrado ni la calidad — [Cognitive Science 2017, PubMed 26888165](https://pubmed.ncbi.nlm.nih.gov/26888165/).
- Schmidhuber (2008/2009): lo interesante es lo que permite al observador **mejorar** su compresión (regularidades
  desconocidas pero aprendibles); en música, ni demasiado familiar ni imposible de aprender. Sus ejemplos (Schönberg menos
  popular que el pop) son ilustrativos, no experimentales — [arXiv 0812.4360](https://arxiv.org/abs/0812.4360).
- Hudson (2011) propone (sin ejecutarlo) medir la relación entre el placer del oyente y la compresibilidad sin pérdida del
  audio, con la hipótesis de que las obras maestras son complejas en apariencia pero muy compresibles —
  [BMC Research Notes 4:9](https://link.springer.com/article/10.1186/1756-0500-4-9). No encontré la prueba realizada.
- Gold, Pearce, Mas-Herrero, Dagher y Zatorre (2019, J. Neurosci. 39(47):9397–9409): con IDyOM (contenido de información =
  predictibilidad; entropía = incertidumbre) sobre música real, hallan zonas óptimas de predictibilidad e incertidumbre para el
  agrado, y una interacción: más preferencia por lo predecible en contextos inciertos —
  [PMC6867811](https://pmc.ncbi.nlm.nih.gov/articles/PMC6867811).
- Cheung et al. (2019, Current Biology 29(23):4084–4092): ~80 000 acordes de canciones del Billboard (solo la armonía,
  sin melodía ni letra). Placer máximo cuando el oyente está seguro y el acorde sorprende, o cuando está inseguro y el acorde
  no sorprende; la interacción se refleja en amígdala, hipocampo y corteza auditiva —
  [PubMed 31708393](https://pubmed.ncbi.nlm.nih.gov/31708393/); [MPG](https://www.mpg.de/14119325/the-science-of-a-billboard-hit-song).
- Martindale y Moore (1989): en temas de música clásica, la complejidad explica el **4 %** de la varianza del agrado y la
  **tipicidad, el 51 %** (citado en North et al. 2017) —
  [North et al. 2017, preprint JCU](https://researchonline.jcu.edu.au/64290/7/JCU_64290_North_et_al_2017_accepted.pdf).
- North et al. (2017) critican que las U invertidas de laboratorio (Berlyne) se obtienen con estímulos extremos (muy
  repetitivos o muy complejos) que el público apenas reconocería como música — mismo preprint.

### Inferences
- Para un juez automático, una medida de un solo número (O/C, compresibilidad, entropía media) es mala candidata: lo que
  tiene apoyo empírico es la **dinámica local** de expectativa (sorpresa dentro de contextos estables, estabilidad dentro de
  contextos inciertos), medida nota a nota o acorde a acorde con un modelo entrenado en el estilo.
- La tipicidad respecto al estilo (un modelo del corpus) explica mucha más varianza del agrado que la complejidad: un juez
  que mida «cuánto se parece al idioma de la época» captará más que uno que mida «cuánta complejidad tiene». Pero ver §2: en el
  mercado, el exceso de tipicidad penaliza.

### Gaps
- No encontré ninguna correlación publicada entre la medida de Birkhoff (o la compresibilidad) de partituras y valoraciones
  humanas de calidad o agrado de música real.
- No encontré una prueba empírica de la «compression progress» de Schmidhuber con oyentes.
- No pude leer los tamaños de efecto exactos de Gold et al. 2019 ni de Cheung et al. 2019 (R², pendientes).

## 2. «Hit song science»: Pachet y Roy (2008), Herremans et al. (dance hits), Interiano et al. (2018), Askin y Mauskapf (2017). Precisión alcanzada y límites

### Takeaway
Desde el audio, la predicción del éxito es **débil**: AUC 0,55–0,67 en validación cruzada (dance hits), ~0,71–0,75 de
exactitud en clases equilibradas (Interiano), que sube a ~0,85 solo al añadir si el artista ya era estrella. Los efectos del
contenido son reales pero pequeños y curvos: la «diferenciación óptima» (ni demasiado típico ni demasiado raro) es el hallazgo
más sólido, y se obtiene **entre canciones que ya entraron en listas**.

### Cited Findings
- Pachet y Roy (ISMIR 2008, pp. 355–360): concluyen que la popularidad no se aprende eficazmente a partir de rasgos de audio
  conocidos; la idea de que se pueda contradice la intuición de cualquier compositor formado —
  [Wikipedia, Hit Song Science](https://en.wikipedia.com/wiki/Hit_Song_Science); registro en
  [researchr](https://researchr.org/publication/PachetR08/bibtex). (El PDF de Sony CSL da 404; no pude verificar sus cifras.)
- Herremans, Martens y Sörensen (2014, J. New Music Research): 21 692 entradas de listas de dance (1985–2013); D1 = top 10
  frente a puestos 30–40 (400 canciones), 139 rasgos de audio. En validación cruzada, el mejor AUC es **0,65** (regresión
  logística y Naive Bayes; exactitud ~64–65 %); en D2 llega a 0,67 y en D3 a 0,61. En la prueba «fuera de tiempo» (último
  10 % por fecha) la logística sube a AUC 0,81 y 80 % de exactitud, pero con un conjunto pequeño; clasifica bien el 83 % de
  los éxitos y solo el 32 % de los no-éxitos — [arXiv 1905.08076](https://ar5iv.labs.arxiv.org/html/1905.08076).
- Herremans y Bergmans (2020): con datos de los primeros oyentes (early adopters) además del audio, AUC 0,77–0,79 —
  [arXiv 2010.09489](https://ar5iv.labs.arxiv.org/html/2010.09489).
- Interiano et al. (2018, Royal Society Open Science 5:171274): >500 000 canciones del Reino Unido (1985–2015); 14 536
  canciones que entraron en listas con rasgos de AcousticBrainz (18 variables: feliz, triste, bailable, voz masculina/
  femenina, géneros, ritmo); bosque aleatorio, clases equilibradas (azar = 0,50, inferencia). Exactitud en 2014: **0,69–0,75
  solo con el audio**; **0,82–0,86 con la variable «superestrella»** (artista con una entrada en los 5 años previos). Las
  canciones con superestrella son el 51–68 % de las que entran en listas frente al 0,09–2 % de las que no. Solo exactitud,
  un año de prueba, sin AUC — [PMC5990848](https://pmc.ncbi.nlm.nih.gov/articles/PMC5990848).
- Askin y Mauskapf (2017, American Sociological Review 82:910–944): ~27 000 canciones del Hot 100 (1958–2016), rasgos de
  Echo Nest; tipicidad = similitud coseno con las canciones de las 52 semanas previas, ponderada por género. Con controles
  (familiaridad del artista, género, apoyo institucional), la tipicidad **baja** el puesto máximo; con término cuadrático,
  U invertida: las más atípicas ganarían pareciéndose más, las más típicas pierden. Ejemplo: «Come Together», tipicidad 0,66,
  >2 DE por debajo de la media de su año, llegó al n.º 1. Una canción 1 DE menos típica que la media (0,75 frente a 0,81)
  permanece ~media semana más (11,5 frente a 11 semanas); +1 DE de tipicidad semanal = bajar ~0,6 puestos más cada semana —
  [PDF del artículo](https://Www.Gwern.net/doc/culture/2017-askin.pdf).
- North, Krause, Sheridan y Ritchie (2017, Empirical Studies of the Arts 35(2):214–229): 143 353 piezas con algún éxito
  comercial en el Reino Unido. Relación energía–popularidad en U; tipicidad positivamente relacionada con el tiempo en listas
  (no con el puesto). Los efectos son minúsculos: en pop, betas de 0,02–0,06 con n ≈ 58 000 —
  [preprint JCU](https://researchonline.jcu.edu.au/64290/7/JCU_64290_North_et_al_2017_accepted.pdf).
  (Contradice en parte a Askin y Mauskapf sobre el signo de la tipicidad: medidas y muestras distintas.)

### Inferences
- El contenido aporta una señal real pero modesta (~0,6–0,75 de AUC/exactitud en el mejor caso, en clases equilibradas);
  el factor dominante es extramusical (fama del artista, apoyo de la industria).
- Askin y Mauskapf y North et al. estudian solo canciones que ya llegaron a las listas: el efecto de la diferenciación
  óptima es **condicional a superar un umbral de oficio**. Para nuestro juez: la tipicidad respecto al estilo es necesaria
  (filtro), y la diferenciación moderada es lo que distingue arriba. Coincide con la «banda» de `evaluador.py` (entre el
  compositor menor, demasiado típico, y el pastiche de LLM, que lo varía todo).
- La subida de AUC en la prueba fuera de tiempo de Herremans (0,65 → 0,81) con un conjunto pequeño ilustra el riesgo de
  sobreinterpretar validaciones con pocos casos — vale para nuestros kits de 4–16 juicios.

### Gaps
- No pude leer el texto de Pachet y Roy 2008 (PDF retirado): faltan sus cifras exactas (base de ~32 000 canciones,
  resultados frente al azar). No las cito.
- No hay estudios equivalentes con rasgos simbólicos (partitura) y éxito comercial a gran escala; el proyecto de CS229
  ([Wang 2014](https://cs229.stanford.edu/proj2014/Kedao%20Wang,%20Predicting%20Hit%20Songs%20with%20MIDI%20Musical%20Features.pdf))
  no es revisado por pares y no lo leí.

## 3. Salganik, Dodds y Watts (2006, MusicLab): influencia social frente a calidad intrínseca. ¿Sirve la popularidad como verdad de referencia de la calidad?

### Takeaway
La popularidad real es una medida ruidosa y en parte arbitraria de la calidad: con las mismas canciones y públicos
indistinguibles, mundos paralelos con influencia social dan éxitos muy distintos. La calidad acota los extremos (lo mejor
casi nunca fracasa, lo peor casi nunca triunfa), pero el medio es impredecible. La verdad de referencia debe ser el juicio
**independiente** (sin señal social), no la popularidad acumulada.

### Cited Findings
- 14 341 participantes, 48 canciones desconocidas, un mundo independiente y 8 mundos con influencia social (veían las
  descargas previas); dos experimentos, el segundo con una señal social más visible. La calidad se definió como la cuota de
  mercado en el mundo independiente — [Salganik, Dodds y Watts 2006, Science 311:854–856](https://pdodds.w3.uvm.edu/research/papers/years/2006/salganik2006a.pdf).
- Los 8 mundos sociales tuvieron más desigualdad (Gini) que el independiente en ambos experimentos (p < 0,01), y más en el
  experimento 2: cuanto más fuerte la influencia, más desigual el resultado — mismo artículo.
- La diferencia media de cuota de una misma canción entre mundos sociales fue mayor que entre subpoblaciones independientes:
  esa impredecibilidad es inherente al proceso y no se elimina sabiendo más de las canciones; «ninguna medida de calidad
  puede predecir con precisión el éxito en una realización concreta» — mismo artículo.
- Las «mejores» canciones nunca fueron muy mal y las «peores» nunca muy bien, pero casi cualquier otro resultado fue posible;
  en cuota de mercado, las mejores fueron las más impredecibles — mismo artículo.
- Salganik y Watts (2008) replicaron resultados similares con otro grupo de participantes — resumen de búsqueda
  ([MusicLab, Princeton](https://www.princeton.edu/~mjs3/musiclab.shtml)).

### Inferences
- Para el proyecto: usar recuentos de grabaciones, oyentes de Spotify o «fama» como verdad de referencia mezcla calidad
  con acumulación social (efecto Mateo). Es preferible el diseño del mundo independiente: jueces que juzgan sin saber qué es
  famoso ni qué es real — exactamente el diseño a ciegas de los kits y de G1.
- La calidad sí determina los extremos: un juez que separe «muy por debajo» de «al nivel del canon» es alcanzable; uno que
  ordene finamente obras buenas entre sí, no (ni siquiera con datos de mercado perfectos).

### Gaps
- No extraje los valores numéricos de Gini (solo están en las figuras del artículo).

## 4. Memorabilidad melódica y pegada: Müllensiefen y Halpern 2014, Jakubowski et al. 2017, Hooked (Burgoyne, Van Balen et al.). Tamaños de efecto

### Takeaway
Hay rasgos melódicos simbólicos que predicen de forma fiable, pero modesta, el recuerdo y los «gusanos de oído»: contorno
global **típico** combinado con algún rasgo local **inusual** (intervalos o pendientes raros), tempo rápido y la rareza de
los motivos respecto al conjunto oído. El éxito comercial y la exposición siguen pesando junto a los rasgos.

### Cited Findings
- Müllensiefen y Halpern (2014, Music Perception 31(5):418–435): 80 frases melódicas desconocidas, tomadas de las voces de
  14 063 canciones pop. Algunos rasgos (densidad de notas, número relativo de cambios de contorno) predicen la memoria
  implícita y la explícita; la complejidad motívica respecto al corpus pop tiene efectos distintos en cada una. Los motivos
  raros respecto al conjunto de prueba predicen aciertos; los motivos raros respecto al corpus predicen **falsas alarmas** —
  [Goldsmiths](https://research.gold.ac.uk/id/eprint/10838); [póster 2011](https://eprints-gro.gold.ac.uk/10216/1/NeuroScMusicPoster_HitsMusicalMemory_2011.pdf).
- Jakubowski, Finkel, Stewart y Müllensiefen (2017, Psychology of Aesthetics, Creativity, and the Arts 11(2):122–135;
  doi 10.1037/aca0000090): gusanos de oído citados por 3 000 encuestados frente a canciones emparejadas; 83 rasgos (FANTASTIC,
  resúmenes estadísticos y basados en corpus) y clasificación automática. Los gusanos tienen contornos globales **más
  comunes**, pendientes medias entre puntos de giro **menos comunes** y tempo más rápido; además, más éxito y más reciente en
  las listas británicas predice más menciones — [Goldsmiths 19405](https://research.gold.ac.uk/19405);
  [APA](https://www.apa.org/news/press/releases/2016/11/earworms). Limitado a géneros populares.
- Hooked (Burgoyne, Bountouridis, Van Balen y Honing, ISMIR 2013): juego para medir la pegada como efecto en la memoria a
  largo plazo (tarea de reconocimiento y de verificación); el piloto halló diferencias significativas en el tiempo de
  reconocimiento entre segmentos de una misma canción — [ISMIR 2013](https://archives.ismir.net/ismir2013/paper/000101.pdf).
- Van Balen, Burgoyne, Bountouridis, Müllensiefen y Veltkamp (ISMIR 2015): rasgos de audio basados en corpus, inspirados en
  FANTASTIC, explican una varianza del reconocimiento en el juego **comparable** a la de los rasgos simbólicos —
  [UvA](https://dare.uva.nl/id/0e1ecfa0-23fe-451d-bc60-3d5f73d8209f).

### Inferences
- La receta empírica de la memorabilidad (contorno típico, detalle atípico) es la misma «diferenciación óptima» de §2, pero
  a escala de melodía. Es coherente con el hallazgo del proyecto (`memorabilidad.py`) de que ningún rasgo aislado predice el
  enganche: los efectos son interacciones típico × atípico.
- La rareza respecto al corpus provoca falsas alarmas (sensación de «ya lo conozco»): un tema demasiado genérico parece
  familiar sin ser memorable. Para el juez, conviene separar «familiar por estilo» de «memorable por sí mismo».

### Gaps
- No pude leer los textos completos: faltan la exactitud de clasificación de Jakubowski et al., los R² de Müllensiefen y
  Halpern y la varianza explicada en Van Balen et al. 2015 (el servidor de Goldsmiths no respondió).
- No encontré trabajos sobre Kronengold (ganchos) con cifras.
- Todo este bloque es música popular; no encontré estudios de memorabilidad melódica con corpus de música clásica de
  cámara, salvo los de Simonton (§5).

## 5. Música clásica: predicción de la canonicidad o la popularidad desde el contenido (Simonton, recuentos de grabaciones, Spotify)

### Takeaway
La única línea sólida es la de Simonton: la originalidad melódica (improbabilidad de las transiciones entre las 6 primeras
notas) se relaciona con la fama del tema, pero la forma no está clara (J invertida en 15 618 temas; lineal positiva en 5 046
temas de 10 compositores). La «U invertida» que se cita es una simplificación. No encontré estudios revisados que predigan el
streaming de obras clásicas desde la partitura.

### Cited Findings
- Simonton (1980, JPSP, «Thematic fame, melodic originality, and musical zeitgeist»): las 6 notas iniciales de **15 618
  temas** clásicos (479 compositores, diccionarios temáticos de Barlow y Morgenstern), originalidad = improbabilidad de las
  transiciones de dos notas; relación en **J invertida** con medidas ecológicas de popularidad (como la describe North et al.
  2017) — [North et al. 2017](https://researchonline.jcu.edu.au/64290/7/JCU_64290_North_et_al_2017_accepted.pdf);
  [stafforini](https://stafforini.com/works/simonton-1980-thematic-fame-melodica/).
- Simonton (1980, Journal of Personality 48(2):206–219): 5 046 temas de 10 compositores eminentes; la fama del tema es
  función **lineal positiva** de la originalidad melódica, no una U invertida; la originalidad crece con el estrés biográfico
  y con el tiempo histórico — [stafforini](https://stafforini.com/works/simonton-1980-thematic-fame-melodic/).
- La conclusión de la U invertida es la más citada, pero hay investigación que no coincide con ella; un preprint de 2022
  propone una nueva fórmula de originalidad y la aplica a 428 piezas del Romanticismo —
  [arXiv 2210.12201](https://arxiv.org/abs/2210.12201) (solo leí el resumen).
- Una réplica con >500 estribillos de canciones populares americanas tempranas (Hass) estudió fama y originalidad —
  [Psychology of Music](https://journals.sagepub.com/doi/full/10.1177/0305735615590429) (no leí el resultado).
- Streaming clásico: Bach encabeza Spotify con ~6–7 millones de oyentes mensuales, seguido de Beethoven; el clásico es ~5 %
  del consumo total pero ~1 % del streaming, muy impulsado por listas de «estudio» o «piano tranquilo» (fuentes
  periodísticas: [Statista](https://www.statista.com/chart/amp/23793/classical-composers-on-spotify);
  [Yahoo/BPI](https://news.yahoo.com/classical-music-sounds-discordant-note-180000333.html)).

### Inferences
- Para obras clásicas, la popularidad medida (grabaciones, streams) está muy contaminada por el contexto de uso (listas
  funcionales de calma) y por la acumulación de fama del compositor: es peor verdad de referencia aún que en el pop.
- La originalidad melódica de Simonton es un rasgo calculable sobre nuestras partituras (transiciones de intervalos frente a
  un corpus), pero su relación con la fama es pequeña y de forma discutida: serviría como diagnóstico de banda («no demasiado
  previsible»), no como objetivo.

### Gaps
- No encontré los coeficientes (r, R²) de Simonton 1980 ni confirmé el estudio de 1986 sobre 1 935 composiciones (la búsqueda
  no lo devolvió; no lo cito como hecho).
- No encontré estudios revisados que relacionen rasgos de partitura con recuentos de grabaciones o streams de repertorio
  clásico.

## 6. Conjuntos de datos públicos con juicios humanos de calidad o preferencia (verdad de referencia utilizable)

### Takeaway
Hay conjuntos recientes con valoraciones de calidad y preferencias por pares, pero son de **audio** generado
(canciones con voz, texto a música), no de partituras de música clásica. Ninguno sirve tal cual para «¿gustaría tanto como
una obra real de cámara?»; sirven para calibrar jueces de audio o como plantilla de diseño.

### Cited Findings
- **SongEval** (mayo de 2025): 2 399 canciones completas (>140 h) con valoraciones de 16 anotadores con formación musical en
  5 dimensiones: coherencia, **memorabilidad**, naturalidad de respiración y fraseo vocal, claridad de estructura y
  musicalidad; datos en Hugging Face (ASLP-lab/SongEval) y GitHub; puntuaciones absolutas, no pares —
  [arXiv 2505.10793](https://arxiv.org/abs/2505.10793); [página](https://aslp-lab.github.io/SongEval).
- **MusicEval**: 2 748 clips de 31 sistemas de texto a música, >13 000 valoraciones de expertos (impresión musical y
  ajuste al texto); según un trabajo de 2025, aún no era público — [arXiv 2504.21815](https://arxiv.org/html/2504.21815v1).
- **MusicPrefs** (183 000 clips, pares de preferencia de colaboración abierta sobre fidelidad y musicalidad) y **Music Arena**
  (preferencias por pares) — citados en [arXiv 2509.00051](https://arxiv.org/pdf/2509.00051); no verifiqué su fecha ni licencia.
- Un trabajo de 2026 advierte de que los evaluadores entrenados con estas valoraciones aprenden **atajos de género** en vez de
  percepción estética — [arXiv 2607.13903](https://arxiv.org/pdf/2607.13903) (solo el título y el resumen de búsqueda).
- MusicLab (Salganik et al.) publicó sus datos de descargas, con un mundo independiente utilizable como «calidad» sin
  influencia social — [Princeton MusicLab](https://www.princeton.edu/~mjs3/musiclab.shtml) (no comprobé el enlace a los datos).

### Inferences
- Para el proyecto, la verdad de referencia más defendible sigue siendo la propia: comparaciones por pares a ciegas frente a
  obras reales del mismo carácter (Bradley–Terry), con jueces independientes. La literatura respalda el diseño (mundo
  independiente de MusicLab; tipicidad + diferenciación) y desaconseja usar la popularidad como etiqueta.
- La dimensión de memorabilidad de SongEval podría servir para comprobar si los rasgos de §4 se trasladan a audio generado,
  pero es canción con voz, no cámara instrumental.

### Gaps
- No encontré conjuntos públicos de partituras (simbólicos) de música clásica con valoraciones humanas de calidad o
  preferencias por pares.
- No pude verificar licencias ni disponibilidad actual de MusicEval, MusicPrefs y Music Arena.
