# La gran música enseña a su oyente

> **Revisado el 16-12-2026:** la «ley del aprendizaje jerárquico» que propone este informe es falsa tal como está formulada (la sorpresa bayesiana sumada es máxima en el azar) y sus pilares empíricos son más débiles de lo que aquí se dice. Ver [Revisión crítica de la ley del aprendizaje](Revisi%C3%B3n%20cr%C3%ADtica%20de%20la%20ley%20del%20aprendizaje.md).

Ninguna teoría matemática o científica, demostrada o validada con oyentes, explica por qué una obra es maestra ni ordena dos versiones de una obra dentro de su idioma. Sí hay, en cambio, una candidata seria. En ella convergen por caminos independientes la teoría de la información, la neurociencia de la expectativa y los modelos computacionales del valor estético: **la calidad no está en cuánto sorprende una obra, sino en cuánto aprende de ella el oyente**, es decir, en la rapidez con que mejora su modelo interno, sumada en los niveles altos de la forma.

Lo demostrado son teoremas sobre las medidas, no sobre la belleza: un proceso de Markov no produce memoria de largo alcance, y la información predictiva vale cero en el azar puro. Lo que tiene apoyo empírico es local: el placer de un acorde según la sorpresa y la incertidumbre, la U invertida, la tensión y el *groove*. Todas las medidas publicadas de obra entera (1/f, Zipf, DFA, redes, topología, planos de entropía) separan la música del ruido, las épocas y los compositores, pero nunca la obra maestra de la obra correcta del mismo estilo. Es justo lo que el proyecto ya ha medido con sus jueces y con su evaluador de banda.

La síntesis que propone este informe es audaz y falsable. La «banda» del maestro sería la **sombra visible de un máximo oculto**: toda cantidad que vale cero en el orden total y en el azar total dibuja una U invertida en las variables de superficie. Si esa cantidad oculta es el aprendizaje jerárquico, debería ordenar las obras dentro de la banda, que es donde la banda no puede. La propuesta se formula como una **ley del aprendizaje jerárquico (LAJ)** con dos cifras medibles sobre la partitura: el aprendizaje, A_ℓ, y el rendimiento de la sorpresa, η_ℓ. Sus predicciones la separan de sus rivales: la tipicidad, la fluidez, la sorpresa media y la hipótesis nula. La más nítida es que, en las 18 revisiones aparentes, la ley debe preferir el original, al revés que el juez Claude sin ayuda.

El proyecto puede ponerla a prueba con lo que ya tiene si cumple cuatro condiciones:

- validar solo con contrastes que dejen fija la procedencia;
- sellar de antemano los conjuntos de confirmación;
- buscar fórmulas con evolución de programas guiada por LLM, con una puntuación hecha solo de verdades comprobables;
- convertir a Goodhart en experimento: un adversario maximiza la ley y jueces de otra familia dicen si lo que sale es mejor música.

Si ninguna fórmula pasa, también se aprende algo: con estos datos, la calidad dentro de la banda no se puede calcular a partir de la partitura.

## Lo demostrado son teoremas sobre las medidas, no sobre la belleza

### Lo que está demostrado

Conviene separar tres pisos, porque la literatura los mezcla a menudo. El primero, **lo demostrado**, contiene resultados matemáticos exactos, y ninguno habla de calidad.

- **Lin y Tegmark** demostraron que **todo proceso de Markov hace decaer exponencialmente la información mutua entre símbolos con la distancia**, mientras que una gramática jerárquica la hace decaer como una ley de potencia ([Lin y Tegmark, *Entropy* 2017](https://ar5iv.labs.arxiv.org/html/1606.06737)). Un trabajo de 2026 añade que esa ley de potencia nace de la jerarquía misma, sin necesidad de ajustar el sistema a un punto crítico ([arXiv 2610.24334](https://arxiv.org/pdf/2610.24334)).
- **Bialek, Nemenman y Tishby** probaron que la información predictiva, la información mutua entre pasado y futuro, crece más despacio que la longitud de la secuencia y **vale cero en los procesos sin memoria**. Su parte divergente mide la complejidad del modelo que hay que aprender ([Bialek, Nemenman y Tishby 2001](https://arxiv.org/abs/physics/0007070)).
- **Abdallah y Plumbley** descompusieron la entropía de cada evento en tres partes: redundancia, ruido residual y tasa de información predictiva, la PIR ([arXiv 1206.0304](https://ar5iv.labs.arxiv.org/html/1206.0304)).
- **Ay, Müller y Szkoła** demostraron que una complejidad efectiva alta (el contenido algorítmico de las regularidades, no del azar) implica una profundidad lógica enorme ([arXiv 0810.5663](https://arxiv.org/pdf/0810.5663)).
- En geometría, Callender, Quinn y Tymoczko establecieron los espacios cociente donde los acordes casi equidistantes se conectan con conducciones de voces mínimas ([Princeton](https://collaborate.princeton.edu/en/publications/generalized-voice-leading-spaces/)).
- Large y sus coautores derivaron de una ecuación de osciladores acoplados que las razones simples tienen regiones de resonancia más anchas, y por tanto más estabilidad ([Large et al. 2016](https://musicdynamicslab.media.uconn.edu/wp-content/uploads/sites/433/2013/12/Large20161.pdf)).

Son teoremas sobre lo que una medida puede o no puede captar, y sobre por qué el sistema tonal es viable. Sus propios autores se niegan a dar el paso al valor. Tymoczko llama «a subtle leap» a leer la distancia en el grafo como desagrado musical ([MTO 16.1](https://mtosmt.org/issues/mto.10.16.1/mto.10.16.1.tymoczko.html)). Mazzola, autor del aparato formal más general, sostiene que el patrón matemático no garantiza buena música ([Marsden 2012](https://www.lancaster.ac.uk/staff/marsdena/publications/MarsdenJMM2012D.pdf)).

### Lo que tiene apoyo empírico

El segundo piso, **lo apoyado empíricamente**, es sólido pero local:

- **Placer de un acorde.** En unos 80 000 acordes de canciones del Billboard, **el placer es máximo cuando un acorde sorprende en un contexto seguro o confirma la expectativa en uno incierto**; la amígdala, el hipocampo y la corteza auditiva reflejan esa interacción ([Cheung et al. 2019](https://pubmed.ncbi.nlm.nih.gov/31708393/)).
- **Melodías reales.** Con IDyOM sobre melodías reales, la imprevisibilidad sigue una U invertida que explica el **26,3 % de la varianza del agrado** ([Gold et al. 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6867811)).
- **La U invertida en la literatura.** En 115 años de estudios, **50 de 57** son compatibles con una U invertida entre complejidad y preferencia ([Chmiel y Schubert 2017](https://researchers.westernsydney.edu.au/en/publications/back-to-the-inverted-u-for-music-preference-a-review-of-the-liter/)).
- **Ritmo.** La síncopa intermedia da más ganas de moverse y más placer ([Witek et al. 2014](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3989225/)). El equilibrio y la uniformidad rítmicos, obtenidos con la transformada de Fourier, afectan a la memoria y al gusto de 177 oyentes ([Milne y Herff 2020](https://infoscience.epfl.ch/record/280081?ln=en)).
- **Tensión.** El modelo de Lerdahl predice bien la tensión percibida ([Lerdahl y Krumhansl 2007](https://zenodo.org/records/887020/files/11799349_Modeling_Musical_Tension.pdf)), y Farbood la modela en el tiempo a partir de varios parámetros ([Farbood 2012](https://bpb-us-e1.wpmucdn.com/wp.nyu.edu/dist/f/11865/files/2020/08/Farbood_2012_Musical_Tension.pdf)).
- **Estabilidad tonal.** La resonancia de Large predice los juicios de estabilidad tonal con r² de 0,77 a 0,90 ([Large et al. 2016](https://musicdynamicslab.media.uconn.edu/wp-content/uploads/sites/433/2013/12/Large20161.pdf)).
- **Consonancia.** Es un fenómeno compuesto de aspereza, armonicidad y familiaridad cultural ([Harrison y Pearce 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7032667)), y cambiar el timbre reconfigura las preferencias ([Marjieh et al. 2024](https://www.nature.com/articles/s41467-024-45812-z.pdf)).
- **Jerarquía.** Los oyentes procesan dependencias anidadas en corales de Bach ([Koelsch et al. 2013](https://pnas.org/content/110/38/15443)). Una gramática jerárquica predice cómo completan frases de jazz, con una ventaja pequeña pero real sobre los bigramas (|ΔELPD| = 1,7) ([Herff et al. 2021](https://escholarship.org/content/qt9w44g4x1/qt9w44g4x1_noSplash_a4af1633fc409e5a5cecee04a798559e.pdf)).

Todo esto mide placer, tensión o expectativa **de un instante o de un fragmento**, no el valor de una obra. Y dos resultados lo frenan:

- la interacción entre sorpresa e incertidumbre **no apareció con fragmentos de música real** en la continuación de Gold ([Gold et al. 2023](https://frontiersin.org/journals/neuroscience/articles/10.3389/fnins.2023.1209398/pdf));
- con piezas nuevas escuchadas varias veces, el agrado sube con la familiaridad en todos los niveles de complejidad, sin U ([Madison y Schiölde 2017](https://www.frontiersin.org/journals/neuroscience/articles/10.3389/fnins.2017.00147/full)).

### Las medidas de obra entera son huellas de procedencia

En la frontera entre el segundo y el tercer piso están las medidas de obra entera, y su veredicto es unánime: **son huellas de procedencia, no de calidad.**

- **1/f.** La música tiene fluctuaciones aproximadamente 1/f ([Voss y Clarke 1975](https://www.nature.com/articles/258317a0)), pero el exponente es una firma del compositor. En 1788 movimientos, **Beethoven sale entre los más predecibles y Mozart entre los menos** ([Levitin, Chordia y Menon 2012](https://pmc.ncbi.nlm.nih.gov/articles/PMC3309746)): dos maestros en extremos opuestos.
- **DFA de la consonancia.** Da 0,87 frente a 0,51 en las versiones barajadas ([Wu et al. 2015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4636347)): separa la música de su barajado, no la buena de la mala.
- **1/f en la interpretación.** Puede salir de procesos autorregresivos de memoria corta ([Colley y Dean 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6502337)).
- **Zipf.** La ley de Zipf–Mandelbrot falla para las notas en un corpus validado (solo el 3 % de las distribuciones pasa la prueba) ([Perotti y Billoni](https://arxiv.org/pdf/1902.06678)).
- **Redes de Bach.** Tienen más información que las aleatorias y se agrupan por forma ([Kulkarni et al. 2024](https://arxiv.org/abs/2301.00783)).
- **Sonatas clásicas.** Decaen exponencialmente en distancias de 1 a 10 notas, con R² entre 0,82 y 0,96 ([Chen-Plotkin, Kulkarni y Bassett 2025](https://arxiv.org/abs/2509.24172)).
- **Plano de entropía y complejidad, y topología.** El plano ordena estilos de canciones y periodos de la pintura ([Ribeiro et al. 2012](https://arxiv.org/abs/1112.2316); [Sigaki, Perc y Ribeiro 2018](https://arxiv.org/abs/1809.05760v1)), y la homología persistente sobre el Tonnetz clasifica estilos ([Bergomi et al.](https://arxiv.org/abs/1602.00739v1)).
- **Encuesta de González-Espinoza.** Es el único intento de relacionar estas medidas con el aprecio: 1281 personas valoraron originales de Bach y Beethoven frente a sustitutos con las mismas correlaciones lineales. Los originales sacaron sobre todo de 8 a 10, pero **los autores no publican prueba estadística** ([González-Espinoza et al. 2017](https://ar5iv.arxiv.org/html/1708.08982)).

### Lo especulativo

El tercer piso, **lo especulativo**, es donde viven todas las «leyes de la belleza»:

- **Schmidhuber.** La belleza como compresibilidad y el interés como progreso de compresión no tienen ni una prueba con música ([Schmidhuber 2009](https://arxiv.org/pdf/0812.4360)).
- **La PIR como ley de calidad.** Se conjeturó en 2009, sin resultados publicados con oyentes. Además, **no tiene cota en los procesos gaussianos de media móvil y se maximiza en líneas brownianas muy suaves**, un aviso de que maximizar una medida sin restricciones premia lo degenerado ([Abdallah y Plumbley](https://ar5iv.labs.arxiv.org/html/1206.0304)).
- **Birkhoff.** La medida M = O/C y sus versiones informacionales solo se han aplicado a pinturas ([Rigau, Feixas y Sbert 2008](https://dugi-doc.udg.edu/handle/10256/3065)). Los modelos de orden y complejidad para partituras se validan solo con otras medidas objetivas, por falta de datos de oyentes ([arXiv 2301.05908](https://arxiv.org/pdf/2301.05908)).
- **Las obras maestras muy compresibles.** Es una hipótesis publicada sin datos ([BMC Research Notes 2011](https://link.springer.com/article/10.1186/1756-0500-4-9)).
- **La teoría de la resonancia neuronal de 2025** se presenta como alternativa a la predicción, pero no propone una medida de valor ([ScienceDaily](https://www.sciencedaily.com/releases/2025/05/250506170920.htm)).
- **Complejidad estadística y complejidad efectiva.** No hay ninguna ε-máquina ni ninguna complejidad efectiva calculada sobre partituras.

| Familia | Demostrado | Apoyado con datos | Especulativo | ¿Ordena dentro de la banda? |
|---|---|---|---|---|
| Información, predicción y compresión | Información predictiva subextensiva, nula en el azar; descomposición de la PIR; complejidad efectiva → profundidad | Placer local según sorpresa × incertidumbre (Cheung, Gold); U invertida (50 de 57 estudios) | Progreso de compresión, PIR máxima, Birkhoff y Bense en música | No probado |
| Geometría y álgebra | Orbifolds, parsimonia, transformada de Fourier de los conjuntos de clases de altura | La distancia del Tonnetz y la espectral predicen la distancia percibida; la de conducción, no (Milne y Holland); el ritmo equilibrado influye en el gusto | Curvas de estabilidad tonal como arquitectura; homología persistente como forma | No: son condiciones de tonalidad, no de calidad |
| Sistemas complejos | Markov → decaimiento exponencial; jerarquía → ley de potencia | 1/f, DFA, Zipf y redes como firmas de música frente a ruido y de compositor | Calidad como perfil multiescala no lineal | No: separan procedencia |
| Gramáticas y dinámica neuronal | Formalismos (GTTM, Rohrmeier, osciladores) | Tensión de Lerdahl y Farbood; la jerarquía se procesa (Koelsch, Herff); estabilidad resonante | El valor como desviación dosificada en varios niveles | No probado |
| Estética formal y computacional | — | Preferencia por pinturas como suma lineal de rasgos con pesos por persona (Iigaya) | Valor = recompensa inmediata + cambio en la recompensa futura (Brielmann y Dayan) | No probado en música |

La conclusión de esta sección coincide con lo que el proyecto ya midió por su cuenta. Sus jueces LLM separan la procedencia y detectan los empeoramientos gruesos, pero quedan al azar frente al gusto del usuario y frente a célebre/olvidada. Su evaluador simbólico separa los extremos y no ordena dentro de la banda ([README del evaluador](../README.md)). No es un fallo de ingeniería: es el estado de la ciencia.

## Cuatro familias apuntan a la velocidad con que aprende el oyente

Si la literatura no ofrece una ley, sí ofrece algo más útil: **cuatro convergencias** entre familias que se desarrollaron por separado. Una ley candidata tiene que nacer de ahí, no de un ajuste a los datos del proyecto.

### El valor está en la derivada del modelo, no en su nivel

Seis formulaciones independientes señalan la misma cantidad:

- **Schmidhuber** define el interés como la derivada temporal de la compresibilidad subjetiva, «la pendiente de la curva de aprendizaje» ([arXiv 0812.4360](https://arxiv.org/pdf/0812.4360)).
- **Van de Cruys** sostiene que el afecto positivo nace de las **tasas positivas de reducción del error de predicción** ([Van de Cruys 2017](https://lirias.kuleuven.be/retrieve/503239)).
- **Brielmann y Dayan** modelan el valor estético como la recompensa sensorial inmediata más **el cambio en la recompensa futura esperada** de un sistema que aprende ([Psychological Review 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC10725758)).
- **Gold** liga la U invertida a la recompensa intrínseca del aprendizaje ([Gold et al. 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6867811)).
- **Abdallah y Plumbley** miden con la PIR la información que un evento aporta sobre el futuro más allá del pasado ([Connection Science 2009](https://core.ac.uk/download/30696123.pdf)).
- **Itti y Baldi** definen la sorpresa bayesiana como lo que un dato cambia las creencias sobre los modelos, no su improbabilidad, y con ella predicen la mirada humana con un AUC de ~0,7 frente a ~0,8 entre observadores ([Itti y Baldi 2005](https://proceedings.neurips.cc/paper_files/paper/2005/file/0172d289da48c48de8c5ebf3de9f7ee1-Paper.pdf)).

Lo que une a las seis es la **velocidad de ganancia del modelo del oyente**, no el nivel de sorpresa. Una nota rara que no enseña nada, el ruido, tiene una sorpresa alta y una ganancia nula.

Hay un puente formal que las notas no explicitan y que este informe propone como inferencia. Por la regla de la cadena, la suma esperada de la sorpresa bayesiana a lo largo de una secuencia es la información mutua entre los parámetros del modelo y los datos. Y esa información es, para modelos paramétricos, la parte divergente de la información predictiva de Bialek, que crece como (k/2)·log N ([Bialek, Nemenman y Tishby](https://arxiv.org/abs/physics/0007070)). En otras palabras, **«cuánto aprende el oyente de la obra» y «cuánta estructura predictiva tiene la obra» son la misma magnitud vista desde dos lados**. La lectura de Rota, que la belleza matemática es «iluminación» (entender por qué algo es así), es la versión fenomenológica de lo mismo. La conexión neural también existe: la belleza matemática activa la misma corteza orbitofrontal medial que la musical ([Zeki et al. 2014](https://doi.org/10.3389/fnhum.2014.00068)).

### La U invertida es la sombra de un máximo

La segunda convergencia es la más importante para el proyecto. La U invertida aparece en todas partes:

- en la preferencia frente a la complejidad (50 de 57 estudios);
- en las melodías fractales, que dejan de sonar musicales fuera de un rango intermedio del exponente β ([Gilden et al.](https://labs.la.utexas.edu/gilden/files/2016/04/fractalmusic.pdf));
- en el *groove*;
- en el sesgo novedad–tipicidad que explica la evolución de los estilos durante cuatro siglos ([Nakamura y Kaneko](https://ar5iv.labs.arxiv.org/html/1809.05832));
- en los temas clásicos, donde la tipicidad explica el 51 % de la varianza del agrado ([North et al.](https://researchonline.jcu.edu.au/64290/7/JCU_64290_North_et_al_2017_accepted.pdf)).

En la máquina, el defecto puede estar en los dos lados. El «Bach» de un VAE recurrente conserva **más** información mutua a distancia que el real, y suena mecánico ([VRASH](https://arxiv.org/pdf/1705.05458)). En el proyecto, el pastiche de LLM lo varía todo y el compositor menor repite y deja el bajo clavado.

La matemática da una explicación sencilla de por qué la U es universal. Las medidas de estructura que mejor definidas están **valen cero en los dos extremos**:

- la complejidad estadística C_μ y la complejidad efectiva son nulas tanto en el orden total como en el azar total ([Shalizi y Crutchfield](https://arxiv.org/pdf/cond-mat/9907176));
- también lo es la complejidad de López-Ruiz del plano de entropía y complejidad ([Ribeiro et al.](https://arxiv.org/abs/1112.2316));
- la información predictiva es nula en el azar y queda acotada en lo periódico.

Si la calidad fuera una cantidad de ese tipo, cualquier variable de superficie que vaya del orden al azar (entropía, sorpresa media, densidad de material nuevo) mostraría la calidad como una U invertida. Y cualquier evaluador construido sobre esas variables separaría los extremos sin poder ordenar el centro. **Es exactamente el comportamiento de la banda de `evaluador.py`.** La hipótesis que se sigue es fuerte: la banda no es la ley, sino su sombra, y la variable oculta podría ordenar donde la sombra no puede.

### La señal está en los niveles altos y en la jerarquía

La tercera convergencia sitúa la señal en los niveles altos:

- Lin y Tegmark atribuyen la ley de potencia a la jerarquía, y el trabajo de 2026 confirma que basta la jerarquía ([arXiv 2610.24334](https://arxiv.org/pdf/2610.24334)).
- Como la música clásica decae exponencialmente entre 1 y 10 notas ([Chen-Plotkin et al.](https://arxiv.org/abs/2509.24172)), la memoria de largo alcance, si existe, está a la distancia de la frase y de la sección.
- Lo que distingue un original de su sustituto lineal es **la no linealidad**, cómo se agrupan los saltos y las secciones ([González-Espinoza et al.](https://ar5iv.arxiv.org/html/1708.08982)).
- La tensión de Lerdahl se **hereda** por el árbol prolongacional, de modo que una superficie quieta convive con una estructura de gran amplitud ([Lerdahl y Krumhansl](https://zenodo.org/records/887020/files/11799349_Modeling_Musical_Tension.pdf)).
- En generación, componer primero un esqueleto mejora las valoraciones, y los oyentes detectan la canción generada sobre todo por la **repetición exacta** ([arXiv 2109.00663](https://arxiv.org/pdf/2109.00663)).

Todo cuadra con el lema que el proyecto ya extrajo de sus calibraciones: **superficie quieta, estructura activa.**

### La geometría da el alfabeto del oyente

La cuarta convergencia asigna a la geometría un papel preciso: **da el alfabeto en el que aprende el oyente, no el valor.**

- La distancia del Tonnetz y la espectral predicen la distancia percibida entre tríadas; la de conducción de voces rinde peor que contar notas comunes ([Milne y Holland 2016](https://oro.open.ac.uk/45862)).
- Las fases de la transformada de Fourier reproducen el espacio tonal de Krumhansl sin escalado multidimensional ([Yust 2017](https://open.bu.edu/handle/2144/39068)).
- La estabilidad resonante de Large define el marco respecto del cual una nota es desviación ([Large et al. 2016](https://musicdynamicslab.media.uconn.edu/wp-content/uploads/sites/433/2013/12/Large20161.pdf)).

Un modelo de oyente que represente la música en esas coordenadas aprenderá lo que aprende un oyente humano, y no lo que aprendería un compresor genérico de ficheros MIDI. Las medidas de compresión dependen mucho de la codificación ([McGettrick](https://arxiv.org/html/2407.12000v1)), así que la elección del alfabeto no es un detalle: es la mitad de la teoría.

| Convergencia | Familias que confluyen | Qué implica para una ley |
|---|---|---|
| El valor es la derivada del modelo | Schmidhuber, Van de Cruys, Brielmann–Dayan, Gold, Abdallah–Plumbley, Itti–Baldi, Bialek | Medir aprendizaje, no sorpresa |
| La U invertida es la sombra de un máximo | Wundt y Berlyne, Gilden, Witek, Nakamura–Kaneko, North; C_μ y complejidad efectiva | La banda no ordena; la variable oculta podría ordenar |
| La señal está en los niveles altos | Lin–Tegmark, González-Espinoza, Lerdahl, Herff, Koelsch | Medir a escala de frase y sección, sobre materiales y no sobre notas |
| La geometría da el alfabeto | Tymoczko, Yust, Milne–Holland, Large | Fijar un oyente de referencia con coordenadas perceptivas |

## La banda sería la sombra de un máximo: la ley del aprendizaje jerárquico

### Enunciado

La ley candidata que se propone es esta:

> **Para un oyente formado en el idioma de una obra, la calidad de la obra crece con la información que el oyente gana sobre el modelo generativo de la obra mientras la escucha, sumada en los niveles jerárquicos y con más peso en los niveles altos, siempre que la superficie quede dentro de la banda de fluidez del idioma.**

Tiene la forma de dos términos de Brielmann y Dayan: una condición de fluidez inmediata y un término de aprendizaje. Hereda de Schmidhuber la dependencia del observador, que aquí se convierte en una virtud: la ley se define **relativa a un idioma**, el romántico o el clásico de cuerda y piano, a través de un oyente de referencia fijo.

### Definiciones operativas

El **oyente de referencia** M_C es un modelo de expectativa de puntos de vista múltiples, al estilo de IDyOM ([Pearce, CMMR 2023](https://zenodo.org/records/10113468/files/cmmr2023_4a-3.pdf)). Tiene dos memorias:

- una **memoria larga**, entrenada con el corpus del carácter C y excluyendo a los compositores de prueba;
- una **memoria corta**, que aprende dentro de la obra con capacidad limitada.

Los **niveles** ℓ y su alfabeto son cuatro:

- **nota**: grado respecto de la tónica local, intervalo, duración y posición métrica;
- **compás**: clase de material, cuantizando contorno, ritmo y función armónica reducida;
- **frase**: secuencia de cifrados y tipo de cadencia;
- **sección**: etiquetas de material de la segmentación por novedad que ya hace `analisis_forma.py`.

Sobre ese oyente se definen tres magnitudes:

```
Aprendizaje en el nivel ℓ:
  A_ℓ(x) = Σ_t D_KL( p(θ_ℓ | x_≤t) ‖ p(θ_ℓ | x_<t) )
  (sorpresa bayesiana sobre los parámetros de la memoria corta del nivel ℓ, sumada a lo largo de la obra)

Rendimiento de la sorpresa:
  η_ℓ(x) = A_ℓ(x) / Σ_t IC_ℓ,t(x)
  (fracción de la sorpresa total que se convierte en conocimiento del modelo; el resto es ruido, el r_μ de Abdallah)

Fluidez de superficie:
  F(x) = distancia de (IC medio, entropía media) en el nivel nota a la nube de maestros del carácter C

Ley:
  Q_C(x) = Σ_ℓ w_ℓ · A_ℓ(x) / T(x),  con w_ℓ creciente con el nivel,  válida si F(x) ≤ δ_C
```

Donde:

- θ_ℓ son los parámetros de la memoria corta del nivel ℓ, y x_≤t los eventos escuchados hasta t;
- IC_ℓ,t es la sorpresa (contenido de información) del evento t en el nivel ℓ;
- T(x) es la duración de la obra; el preregistro debe fijar si la ley se normaliza por la duración o se compara con longitudes emparejadas, porque la información aprendible crece con el logaritmo de la longitud;
- δ_C es el ancho de la banda del carácter.

La cifra η_ℓ es la versión acotada de la PIR: evita la patología de maximizar la PIR en bruto, igual que la razón PIR/h_μ que proponen las notas.

### Por qué no premia la repetición ni el azar

La elección de la sorpresa bayesiana sobre los parámetros, y no de la compresibilidad, es deliberada. Una medida de compresión premia la repetición literal: cuantas más veces se repite un motivo, más bits se ahorran. Por eso la compresibilidad, como la O/C de Birkhoff, empujaría hacia el compositor menor, que es la inversión que ya sufre la superficie del evaluador. En cambio, la sorpresa bayesiana sobre los parámetros se apaga cuando el modelo ya ha aprendido el motivo: la repetición literal aporta cada vez menos.

Al otro extremo, el azar mueve la creencia hacia «todo es igual de probable» y ahí se queda. La predicción teórica es una U invertida en las secuencias sintéticas. Pero es una predicción: el primer paso del programa experimental es comprobarla antes de tocar una sola obra.

### Predicciones por grupo

| Grupo | IC de superficie | A en frase y sección | η | Lo que predice la ley |
|---|---|---|---|---|
| Maestro | Media, dentro de la banda | Alto | Alto | Máximo de Q en su carácter |
| Compositor menor | Baja | Bajo: aprende pronto y deja de aprender | Medio o alto | Q bajo, aunque su superficie esté en la banda |
| Pastiche de LLM | Alta | Bajo o medio: lo nuevo no se deja aprender | Bajo | Q bajo; F fuera de la banda por arriba |
| Revisión «aparente» de Claude sobre un maestro | Igual o menor | Menor que el original | Menor | El original gana |
| Perturbación FLIP (daño conocido) | Variable | Menor | Menor | Baja |
| Cambio STAY (neutro: transporte, tempo) | Igual | Igual | Igual | No se mueve más que el ruido |

### Seis corolarios comprobables por separado

La ley se descompone en mecanismos que el compositor puede controlar y que se miden aparte. Todos son especulativos, y cada uno tiene su propia predicción.

**El cobro de la sorpresa.** Un evento sorprendente se «cobra» cuando su patrón reaparece después y ya no sorprende: la caída de su sorpresa en apariciones posteriores mide cuánto enseñó. La hipótesis es que el maestro concentra la sorpresa en desviaciones que luego se cobran, la «iluminación» de Rota, y el pastiche en desviaciones que nunca vuelven. Es la traducción jerárquica de la interacción de Cheung: sorpresas en contexto seguro que acaban siendo contexto seguro.

**El cambio colocado.** Un regreso con un solo cambio enseña una transformación, y por tanto suma A en el nivel de sección. Uno literal no suma casi nada; uno que lo cambia todo, tampoco. Conecta con la regla del método 2, «repetición en bloque con un cambio colocado».

**El bajo que conversa.** La transferencia de entropía entre bajo y melodía, TE_bajo→mel = I(M_t; B_<t | M_<t), y la inversa, mide cuánto se aprende del acoplamiento entre voces. La predicción es una conversación en las dos direcciones y moderada en el maestro, una TE cercana a cero en el bajo clavado del menor y una TE alta pero sin estructura en el pastiche. Solo se ha medido en improvisación ([Gokul, Francis y Dubnov](https://arxiv.org/abs/2402.06810)); en polifonía escrita sería nuevo.

**La memoria a escala de frase.** La información mutua entre etiquetas de material a distancias de 1 a 64 compases debería mostrar picos en los regresos y una cola lenta en el maestro, un decaimiento rápido en el pastiche y una meseta alta y plana en el menor. La no linealidad se controla con sustitutos que conservan el espectro (IAAFT), como en González-Espinoza.

**La tensión profunda frente a la de superficie.** Con la tensión de Lerdahl, la razón R = var(T_jerárquica) / var(T_superficie) debería ser alta en el maestro, baja en el pastiche, y en el menor las dos varianzas deberían ser bajas.

**La novedad llega cuando se agota el aprendizaje.** Herrmann y Schmidhuber formalizan en 2026 el interés como una heurística del progreso de compresión *futuro*, que depende del tiempo transcurrido desde el último avance ([arXiv 2605.14831](https://arxiv.org/abs/2605.14831)). La traducción musical es comprobable: en el maestro, las fronteras de sección coinciden con la caída de la tasa de aprendizaje de la sección en curso. El pastiche trae material nuevo antes de esa caída, y el menor mucho después.

Hay también una **versión fuerte**, más especulativa y difícil de medir. Bialek distingue procesos cuya información aprendible crece como log N, con un número finito de parámetros, de otros donde crece como una potencia, porque el modelo crece con los datos. La versión fuerte diría que la gran música pertenece a la segunda clase: cada sección añade estructura derivada que el oyente puede aprender. El pastiche y el menor serían procesos de modelo finito disfrazados. Con obras de 200 a 400 notas por voz, distinguir N^α de log N dentro de una obra es casi imposible; habría que probarlo a escala de corpus.

### Las rivales y las pruebas que las separan

Una ley no se pone a prueba sola: tiene que ganar a rivales con predicciones distintas.

- **R1, tipicidad.** La banda misma es la ley: la calidad es la cercanía al centro del idioma con novedad moderada.
- **R2, fluidez o compresibilidad.** Es la línea de Birkhoff, la de Reber y la hipótesis de las obras maestras compresibles.
- **R3, sorpresa media en U.** Es la ley local de Gold, promediada sobre la obra.
- **R4, la hipótesis nula.** Dentro de la banda, la calidad no es función de la partitura: es fama, familiaridad e interpretación. MusicLab la respalda en el pop: las mejores canciones casi nunca fracasaron, pero casi cualquier resultado intermedio fue posible ([Salganik, Dodds y Watts](https://pdodds.w3.uvm.edu/research/papers/years/2006/salganik2006a.pdf)).

| Prueba | LAJ | R1 tipicidad | R2 fluidez | R3 sorpresa media | R4 nula |
|---|---|---|---|---|---|
| Original frente a revisión aparente de Claude (18) | Original | Revisión, más típica | Revisión, más compresible | Indeterminada | Azar |
| Maestro frente a menor, compositores retenidos | Maestro | Empate | Menor | Depende del lado de la banda | Azar |
| Pares de igual superficie que solo difieren en A | Mayor A | Indiferente | Indiferente | Indiferente | Azar |
| Regreso con cambio colocado frente a literal y frente a todo cambiado | Colocado | Literal | Literal | Depende del lado de la banda | Azar |
| Célebre frente a olvidada (9) | Célebre, débil | Indeterminada | Indeterminada | Indeterminada | Azar |

La primera fila contiene el hallazgo más elegante de este informe. Sin ayuda, el juez Claude prefiere la «mejora» de Claude sobre Brahms, Beethoven, Schumann o Bach en 14 de 18 obras ([README del evaluador](../README.md)). Es lo que predicen R1 y R2, la conducta de un **medidor de fluidez**. Cuadra con lo que se sabe de los jueces LLM: premian lo de menor perplejidad ([Wataoka et al.](https://arxiv.org/abs/2410.21819)). La LAJ predice lo contrario, y por un mecanismo concreto que se puede auditar: las correcciones de Claude borran desviaciones que el original cobraba más adelante. **Si en esos 18 pares la ley prefiere el original y localiza la pérdida en los compases revisados, tendrá a la vez poder predictivo y una explicación del sesgo del juez.**

## Solo los contrastes que fijan la procedencia pueden validar una ley

### La trampa de las etiquetas de procedencia

La lección más cara del proyecto es metodológica: **todo lo que se entrena con etiquetas de procedencia aprende procedencia.** Las etiquetas «maestro», «menor», «pedagógico» y «LLM» son abundantes y gratuitas, pero un discriminador que las separe puede estar detectando la época, la notación, la escritura idiomática o el acento de Claude. Por eso la superficie del maestro separa 29 de 29 frente al LLM y se invierte frente al compositor menor.

Una ley de calidad tiene que validarse, sobre todo, con contrastes en los que **la procedencia queda fija** y solo cambia lo que la ley dice medir. El proyecto tiene una escala de verdades ordenada por cuánto controlan la procedencia:

- **Misma obra, cambio controlado.** El banco FLIP/STAY y las 18 revisiones aparentes dejan fijos el compositor, la obra y casi todos los compases. Es la verdad más limpia. Con todo, la revisión aparente supone que el original es mejor: es verdad por construcción, no por escucha.
- **Mismo compositor.** Los 9 pares de célebre frente a olvidada del mismo álbum dejan fijos el compositor y el género, pero arrastran la fama y las listas funcionales.
- **Misma época y carácter.** El maestro frente al menor deja fijo el idioma a grandes rasgos.
- **Procedencia distinta.** El maestro frente al pastiche o frente a nuestras obras es el contraste más fácil y el menos informativo sobre calidad.
- **Juicios externos.** La escala Bradley–Terry de un juez de otra familia (G1, de Gemini), sobre obras reales y nuestras versiones de m24 a m27, aporta un orden que no viene de Claude. Las escuchas del usuario aportan el gusto, a un ritmo que nunca dará potencia por sí solo.

### Lo que no sirve como verdad de agrado

Conviene dejar fijado lo que no sirve. **No hay ningún conjunto público de valoraciones de agrado o de calidad de obras clásicas de cámara.** El nodo osf.io/p6vkg no lo es: según la API de OSF son bandas sonoras de cine con valoraciones de emoción, de Eerola y Vuoskoski (2011) ([OSF, nodo p6vkg](https://api.osf.io/v2/nodes/p6vkg/)). Puede servir para estudiar emoción, no como verdad del agrado clásico.

La popularidad tampoco sirve como verdad de calidad. En MusicLab, la influencia social volvió el éxito desigual e impredecible ([Salganik, Dodds y Watts](https://pdodds.w3.uvm.edu/research/papers/years/2006/salganik2006a.pdf)). Por eso el par célebre/olvidada solo cuenta como prueba de bonificación: si la ley acierta, es llamativo; si falla, no la refuta.

### Potencia estadística

La potencia fija umbrales duros que conviene escribir antes de medir. Todas las cifras son cálculos propios, con prueba unilateral y el signo fijado en el preregistro:

- **Célebres.** Con 9 pares, solo **8 de 9** es significativo (p ≈ 0,02); 7 de 9 da p ≈ 0,09.
- **Revisiones aparentes.** Con 18 pares hacen falta **al menos 13 de 18** (p ≈ 0,048).
- **Maestro frente a menor.** Con 30 obras por grupo, un AUC de 0,70 tiene un intervalo del 95 % de aproximadamente **0,57 a 0,83** (método de Hanley y McNeil): un efecto moderado se ve si los grupos tienen decenas de obras por carácter.
- **Escuchas del usuario.** Los 8 veredictos solo pueden descartar una ley que acierte casi siempre, como ya establecía el informe anterior.

| Contraste | Qué deja fijo | Tamaño | Criterio de éxito (unilateral, signo preregistrado) | Uso |
|---|---|---|---|---|
| FLIP / STAY | La obra salvo el cambio | Banco del proyecto (40 FLIP ya medidos con jueces) | Baja en cada tipo de daño; no se mueve en STAY más que el ruido de remuestreo | Una parte para descubrir y otra sellada |
| Revisión aparente | La obra salvo 3–6 compases | 18 pares | ≥ 13 de 18 a favor del original | Sellado, decisivo |
| Maestro frente a menor | Carácter y época aproximada | Decenas por carácter | AUC dejando fuera a un compositor cada vez, con IC 95 % > 0,5 | Descubrir con unos compositores, confirmar con otros |
| Pares de igual superficie | IC de superficie, plan tonal, longitud | Por fabricar | G1 en los dos órdenes; intervalo Bradley–Terry que excluye 0 | Sellado, causal |
| Célebre frente a olvidada | Compositor y álbum | 9 pares | ≥ 8 de 9 | Sellado, no decisivo |
| Escala BT con G1 | — | Reales y versiones m24–m27 | Spearman con IC 95 % > 0 | Sellado |
| Escuchas del usuario | — | 8 veredictos y los que se acumulen | Solo descartan | Calibración a largo plazo |

Un control adicional cierra la puerta al atajo: **la puntuación de la ley no debe permitir adivinar el compositor ni la época mejor de lo que permite adivinar la calidad.** Si un clasificador entrenado solo con Q y sus componentes identifica al compositor con facilidad, la ley mide procedencia, por buena que sea su separación.

## Un torneo sellado entre teorías y programas evolucionados

### Por qué ahora y qué puede hacer la IA

El descubrimiento asistido por IA funciona hoy **cuando existe un evaluador automático barato y fiable**. AlphaEvolve combina modelos Gemini con un código que evalúa las soluciones y un algoritmo evolutivo; así mejoró, por ejemplo, la cota del número de besos en 11 dimensiones de 592 a 593 ([DeepMind](https://deepmind.google/discover/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/)). Sus autores, con Tao, advierten que **solo sirve para problemas que se pueden comprobar con código** ([Georgiev et al.](https://arxiv.org/pdf/2511.02864)). Los agentes han empezado a resolver problemas de Erdős ([arXiv 2601.22401](https://arxiv.org/abs/2601.22401); [Quanta](https://www.quantamagazine.org/how-ai-tore-through-a-mathematical-community-20260803/)).

En ciencia cognitiva, el mismo esquema ya descubre modelos legibles del comportamiento:

- CogFunSearch encuentra programas que superan a los mejores modelos cognitivos, pero **una red neuronal sin restricciones los supera a ellos** ([Castro et al., ICML 2025](https://proceedings.mlr.press/v267/castro25a.html)).
- GeCCo valida siempre con datos retenidos y publica su código ([Rmus et al.](https://arxiv.org/abs/2502.00879v3)).
- Centaur muestra que un modelo grande que predice conductas puede guiar la construcción de un modelo legible ([Binz et al., Nature 2025](https://pubmed.ncbi.nlm.nih.gov/40604288/)).

Nadie, en lo que encontraron las notas, ha aplicado estas herramientas a una ley de preferencia estética, ni visual ni musical. **Es un hueco abierto, y el proyecto tiene justo lo que falta en estética: verdades comprobables por código** (los contrastes que dejan fija la procedencia) y un generador capaz de fabricar obras enteras a la carta.

La propuesta es usar a los agentes en cinco papeles:

- **formalizar** cada teoría en código sobre la representación del proyecto: la PIR, la sorpresa bayesiana, la tensión de Lerdahl, una gramática de tipo Rohrmeier sobre los cifrados, la transferencia de entropía y la información mutua por materiales con sus sustitutos;
- **evolucionar** programas que combinen y superen esas formalizaciones;
- **demostrar** propiedades de la medida ganadora: que se anula en los dos extremos, que no cambia con el transporte, que está acotada para generadores de Markov de orden finito. Esta es la parte de una «ley de la belleza» que sí se puede demostrar: no que la medida sea la belleza, sino que tiene la forma que la teoría exige;
- **atacar** la medida, como adversarios;
- **auditar** los atajos, como escépticos.

### Fase 0: el oyente de referencia y la prueba de los dos extremos

Antes de mirar una sola obra se entrena el oyente M_C por carácter y se comprueba con secuencias sintéticas que cada medida candidata tiene la forma prometida:

- casi nula en las secuencias aleatorias con las mismas distribuciones marginales;
- casi nula en los bucles literales;
- máxima en medio.

Las obras maestras sirven también de control: barajadas a escala de nota, de compás, de frase y de sección. Si la medida no cae al destruir la escala que dice medir, no mide esa escala.

Este paso replica a escala de obra la idea del Triángulo melódico de Abdallah, cuyos resultados de preferencia nunca se publicaron ([Ekeus et al. 2012](https://ojs.aaai.org/index.php/AIIDE/article/view/12558)). También previene la patología gaussiana de la PIR. Es barato y decisivo: **una medida que no pase la prueba de los dos extremos queda descartada sin gastar ninguna verdad.**

### Fase 1: preregistro y sobres sellados

Un commit con su hash fija varias cosas a la vez:

- las hipótesis (la LAJ, los seis corolarios y las cuatro rivales);
- el signo esperado de cada predicción y los estimadores, con sus hiperparámetros;
- la normalización por la duración;
- los umbrales de la sección anterior.

El mismo commit declara **sellados**, sin abrir hasta la fase 4:

- las 18 revisiones aparentes y los 9 pares célebre/olvidada;
- los juicios de G1 sobre el examen fijo y las escuchas del usuario;
- un tercio de los compositores de cada carácter, elegidos al azar con semilla publicada.

Lo que quede fuera de los sobres es el conjunto de descubrimiento.

### Fase 2: torneo de teorías, sin búsqueda

Se calculan la LAJ, sus corolarios, las rivales y la banda actual de `evaluador.py` sobre el conjunto de descubrimiento, y se responden tres preguntas:

- ¿separa cada medida al maestro del menor dejando fuera a un compositor cada vez?
- ¿responde al FLIP sin moverse en el STAY?
- ¿**añade capacidad predictiva a la banda**? Esto se comprueba con una regresión logística anidada (banda sola frente a banda más A_alto), siempre dejando fuera a un compositor cada vez.

Esta última pregunta pone a prueba directamente la tesis de la «sombra»: si la banda ya lo explica todo, la variable oculta no existe o no se ha medido bien. La fase cuesta poco porque reutiliza `expectativa.py`, la segmentación de `analisis_forma.py` y los eventos que ya genera `compilar.py`.

### Fase 3: descubrimiento asistido, al estilo de AlphaEvolve

Una población de programas cortos en Python, que leen los eventos o la partitura en texto, evoluciona con mutaciones propuestas por LLM de **dos familias**, Claude y Gemini, para no heredar el punto ciego de una sola. La población inicial siembra las formalizaciones de la fase 2, de modo que la búsqueda recombina teoría y no parte de cero. Se puede reutilizar el código abierto de GeCCo.

La puntuación de cada programa usa **solo verdades comprobables del conjunto de descubrimiento**:

- el AUC de maestro frente a menor, dejando fuera a un compositor cada vez, con el mayor peso;
- la caída con el FLIP y la invariancia con el STAY;
- pasar la prueba de los dos extremos;
- una penalización si la puntuación permite descodificar el compositor;
- una penalización por longitud del programa, al modo de la mínima longitud de descripción (MDL);
- la invariancia al transporte.

Ningún juicio de juez entra en la puntuación: un juez dentro del bucle de optimización acaba siendo el objetivo, y el proyecto ya sabe que J2 comparte el gusto del compositor.

Por el mismo camino corren dos variantes:

- una regresión simbólica sobre la biblioteca de rasgos ya calibrados. Es más barata, pero hay que tener presente que los métodos con LLM se han validado sobre todo recuperando fórmulas físicas conocidas ([arXiv 2609.01552](https://arxiv.org/pdf/2609.01552));
- una sonda lineal sobre embeddings simbólicos (CLaMP 3 o MusicBERT), entrenada solo con maestro frente a menor y destilada después en una fórmula legible.

Una sonda que funciona no prueba que el modelo use ese rasgo: hay que intervenir a lo largo de la dirección, como en Othello-GPT ([Nanda](https://www.neelnanda.io/mechanistic-interpretability/othello)). La lección de CogFunSearch avisa de antemano: la sonda predecirá mejor y la fórmula será más legible. Se prefiere la fórmula si generaliza fuera de la distribución.

**Se registra cada programa evaluado.** El número total de intentos K es lo que permite corregir el sesgo de selección: el mejor de mil programas pasa una prueba débil por azar.

### Fase 4: confirmación sellada, una sola vez

Como mucho tres finalistas, con la corrección de Bonferroni (α/3), se miden **una sola vez** frente a los sobres:

- los compositores retenidos;
- las 18 revisiones aparentes (≥ 13 de 18 a favor del original, con la pérdida localizada en los compases revisados);
- la escala Bradley–Terry de G1;
- los 9 pares célebres, como bonificación.

Un finalista que falla aquí no se retoca y se vuelve a probar con los mismos sobres: se registra como refutado. Si hace falta otra ronda, necesita sobres nuevos, por ejemplo revisiones aparentes de otras 18 obras maestras.

### Fase 5: intervención causal con pares de igual superficie

La prueba más fuerte la puede hacer este proyecto mejor que nadie. Toda la evidencia publicada sale de fragmentos. **El compositor del proyecto puede fabricar obras enteras controladas**: pares que difieren en A_alto y mantienen la sorpresa de superficie, el plan tonal, la longitud y la instrumentación. Por ejemplo, un regreso con el cambio colocado frente a uno literal, o una desviación que se cobra frente a otra igual de sorprendente que no vuelve.

G1 los juzga en los dos órdenes y se colocan en la escala Bradley–Terry frente a las obras reales del mismo carácter. Si los jueces de otra familia, y con el tiempo el oído del usuario, prefieren de forma sistemática la versión con más A, la ley pasa de correlación a **causa**. Las rivales R1 a R3 predicen indiferencia en esos pares, así que este experimento es el que más poder tiene para separarlas.

### Fase 6: generalización

Una ley que solo funcione en los lentos no es una ley. Se repite el protocolo en los rápidos y en el vals y se pasa el examen fijo de 6 encargos con obras que el compositor no estudia. Mientras tanto, cada escucha del usuario se registra como calibración a largo plazo.

| Fase | Qué | Datos | Qué refuta la ley |
|---|---|---|---|
| 0 | Oyente de referencia y prueba de los dos extremos | Corpus por carácter; secuencias sintéticas y barajadas | No anularse en el azar o en los bucles; no caer al barajar la escala que mide |
| 1 | Preregistro y sobres sellados | — | — |
| 2 | Torneo de teorías | Conjunto de descubrimiento | No separar al maestro del menor; no responder al FLIP; no añadir nada a la banda |
| 3 | Búsqueda evolutiva, regresión simbólica y sonda destilada | Conjunto de descubrimiento; aptitud solo con verdades comprobables | (Fase de búsqueda; registra K) |
| 4 | Confirmación sellada | Compositores retenidos, revisiones, G1, célebres | < 13 de 18 en las revisiones; IC del AUC que incluye 0,5; Spearman ≤ 0 con G1 |
| 5 | Pares de igual superficie | Obras fabricadas por el compositor; G1 y escala BT | La versión con más A no gana |
| 6 | Generalización | Otros caracteres; examen fijo | Funcionar solo en un carácter |

## Goodhart convertido en experimento

### Cómo se sobreajusta y cómo se evita

El sobreajuste amenaza este programa de cuatro maneras conocidas:

- **Muestras pequeñas.** Decenas de obras por grupo, 18 revisiones, 9 pares.
- **Selección entre muchos programas.** La búsqueda evolutiva es, por diseño, una máquina de sobreajuste.
- **Fugas.** Las mismas obras en la calibración y en la prueba; el proyecto ya aprendió a no fijar reglas con la obra que luego evalúa.
- **Atajos de procedencia.** La época, la notación o el acento de Claude se cuelan como si fueran calidad.

Las defensas ya están descritas: dejar fuera a un compositor cada vez, sobres que se abren una vez, mínima longitud de descripción, registro de K, la penalización por procedencia y la prueba de los dos extremos. Pero hay un riesgo que ninguna de ellas cubre y que es central en un proyecto que compone. **Una medida que se convierte en objetivo deja de medir.** NotaGen lo mostró en música simbólica: al optimizar su recompensa de semejanza, la perplejidad subió ([NotaGen](https://arxiv.org/html/2502.18008v4)). Y la PIR muestra la forma matemática del peligro: su máximo sin restricciones es una línea browniana, no una melodía ([arXiv 1206.0304](https://ar5iv.labs.arxiv.org/html/1206.0304)).

### El adversario: Goodhart como prueba de suficiencia

La propuesta es usar a Goodhart como prueba. Un **agente adversario** recibe la ley ganadora y una sola orden: maximizarla con libertad total, sin las reglas de la skill. Si encuentra obras degeneradas con Q alto que G1 y la escala Bradley–Terry rechazan frente a las obras reales, la ley queda **refutada como condición suficiente**, aunque pueda seguir siendo necesaria. La restricción que la repararía (por ejemplo, un techo para η en el nivel nota, o un mínimo de fluidez más estrecho) se añade y vuelve a la fase 4 **con sobres nuevos**.

Una ley de la calidad digna del nombre debe sobrevivir a su propio maximizador. Es una prueba más dura que cualquier correlación, y casi ninguna teoría estética se ha sometido a ella.

### La prueba constructiva y las reglas de uso

Solo si la ley sobrevive al adversario se hace la prueba constructiva. El compositor trabaja el examen fijo en dos condiciones a ciegas para los jueces: con la ley como diagnóstico y sin ella. La medida de éxito es la que el proyecto ya adoptó: **la distancia a los maestros en la escala Bradley–Terry**, no ganarles. Si la condición con la ley no acerca las obras a los maestros más de lo que permite el intervalo, la ley no sirve para componer, aunque sirva para medir.

Mientras tanto rigen cuatro reglas:

- el compositor no ve el código de la ley ni los sobres;
- la ley se usa como diagnóstico, nunca como objetivo directo;
- el banco de verdades se renueva cuando el compositor lo satura;
- ninguna regla nueva nacida de la ley entra en la skill sin pasar el examen fijo.

### Las probabilidades, dichas claro

Conviene ser honesto sobre las probabilidades. La predicción teórica más segura es la de la fase 0: las medidas de aprendizaje tendrán forma de U en los datos sintéticos. La más arriesgada es la de la fase 5. La hipótesis nula R4 tiene apoyo serio:

- la fama decide gran parte del éxito ([MusicLab](https://pdodds.w3.uvm.edu/research/papers/years/2006/salganik2006a.pdf));
- la familiaridad domina el agrado ([Madison y Schiölde](https://www.frontiersin.org/journals/neuroscience/articles/10.3389/fnins.2017.00147/full));
- en el propio proyecto, `expectativa.py` y `memorabilidad.py` no predicen el enganche de las obras célebres frente a los controles.

Este último dato apunta en la misma dirección que la LAJ: las medidas de nota se quedan cortas y, si hay señal, está en los niveles altos. Pero también es compatible con que no haya señal.

## Conclusión

Esta síntesis aporta una explicación común a los dos fracasos medidos del proyecto. El juez Claude sin ayuda se comporta como un medidor de fluidez: prefiere lo típico y lo de baja perplejidad, y por eso aplaude sus propias correcciones a Brahms. El evaluador de banda mide la distancia al centro del idioma. Ninguno de los dos mide aprendizaje. Si la teoría convergente es cierta, ambos miran la sombra de la calidad y no la calidad: separan extremos porque la sombra tiene forma de U, y no ordenan dentro porque dentro de la U la sombra es plana. La ley del aprendizaje jerárquico es la apuesta de que la variable oculta existe, se puede calcular sobre la partitura con un oyente de referencia del idioma y ordena donde la sombra no puede. Su predicción más barata y más distintiva, que en las 18 revisiones aparentes el original gana porque Claude borra desviaciones que el maestro cobraba después, se puede comprobar con herramientas que el proyecto ya tiene.

Lo nuevo no es solo la hipótesis, sino el tipo de laboratorio. La estética experimental lleva un siglo trabajando con fragmentos porque no podía fabricar obras enteras controladas ni comprobar a escala sus fórmulas. Este proyecto puede hacer las tres cosas: generar pares de igual superficie, hacer evolucionar programas contra verdades comprobables y someter cada ley a un adversario que la maximiza. Si una fórmula sobrevive al torneo sellado, a la intervención causal y a su propio maximizador, será lo más parecido a una ley de la calidad musical que se haya puesto a prueba. Si ninguna sobrevive, el proyecto habrá demostrado algo igual de útil para su método: que, dentro de la banda, la calidad no se lee en la partitura con estos datos. Entonces el oído del usuario, acumulado obra a obra, seguirá siendo la única verdad que no se puede sustituir.
