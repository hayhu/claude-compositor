# La estructura a gran escala en la composición por máquina, y qué nos sirve (14-12-2026)

**Encargo.** El usuario quiere reunir, «en gigante», las técnicas para crear obras reales y completas,
no piezas «para jugar». Nuestras obras suenan correctas, pero no «redondas». Este estudio revisa cómo
han resuelto la **forma global** (repetición, retorno, desarrollo, proporción y final) los sistemas de
composición algorítmica y con IA, desde EMI hasta los LLM de 2026, y qué se puede trasladar a nuestro
flujo: plan → particella → LilyPond → analizador → crítico → escucha.

Las fuentes están al final, con su URL, arXiv o DOI. Las cifras que se citan son las que dan los
autores; donde solo se ha leído el resumen, se dice.

---

## 0. Tesis en cinco puntos

1. **La forma no emerge: se impone.** En cuarenta años de literatura, ningún sistema que genera nota
   a nota, sin un plan explícito, consigue forma global. Los que la consiguen la fijan antes, en un
   nivel superior: una plantilla, una gramática, etiquetas de sección o un plan compás a compás. Eso
   ya lo hacemos (`plan.toml`, particella), así que nuestro fallo es otro.
2. **El mejor andamiaje es prestado.** Tres sistemas independientes (Racchmaninof, MorpheuS y el
   C-RBM de Lattner) llegan a lo mismo: **se toma de una obra real el mapa de repeticiones**, es decir,
   qué vuelve, dónde, transportado o no y con cuánta variación, y se rellena con notas nuevas. Es
   el «modelado de una obra maestra» de `composicion-global.md` §7, pero medido y no a ojo.
3. **La repetición está resuelta; el desarrollo, no.** La revisión de Bhandari y Colton (2024)
   concluye que los sistemas ya reproducen motivos y repeticiones, pero no el **desarrollo de los
   temas a lo largo de una obra larga**. Es exactamente lo que separa lo «correcto» de lo «redondo».
4. **Nuestro síntoma es el contrario del de las redes neuronales.** Las redes **derivan**, porque nada
   vuelve. Nosotros, con plan, tenemos los dos extremos y nos falta el centro:
   - o **calcamos**: el regreso idéntico (defecto 12) o el bajo calcado;
   - o **estrenamos**: células que no vuelven (17) y secciones yuxtapuestas (26).

   Falta la banda media, la **repetición variada**. Hipótesis: el LLM está entrenado para no
   repetirse, y cuando se le pide que repita, copia. Se puede medir con una matriz de autosimilitud
   (§11).
5. **Lo que se evalúa en fragmentos cortos esconde la forma.** Casi todas las «pruebas de Turing»
   musicales usan extractos de 30 s, y nuestro falsificador también: tramos de igual longitud y sin
   final. Así se mide el estilo de la superficie, no la redondez. Hace falta una prueba de la obra
   entera.

---

## 1. EMI (Experiments in Musical Intelligence), de David Cope

**Qué hace.** Cope empezó EMI hacia 1981 para salir de un bloqueo creativo. Parte de una base de datos
de obras de un compositor (corales de Bach, mazurcas de Chopin, sonatas de Mozart) y trabaja en tres
pasos:
- **Firmas** (*signatures*). Busca patrones breves, de unas pocas notas o pulsos, que se repiten en
  varias obras del mismo autor, a menudo cadenciales. Son la huella del estilo, y EMI las protege
  para que aparezcan en la obra nueva.
- **SPEAC.** Etiqueta cada fragmento por su **función** en la frase: *Statement* (afirmación),
  *Preparation* (preparación), *Extension* (extensión), *Antecedent* (antecedente) y *Consequent*
  (consecuente). Así, al recombinar, un fragmento solo ocupa un lugar que pide su misma función.
- **Recombinación.** Corta las obras en pulsos o compases y los reensambla: el pulso siguiente debe
  enlazar con el anterior como enlazaba en su original (las mismas notas de destino), y el conjunto
  sigue un esquema formal, que a menudo se toma de una obra modelo. Cope habla también de *earmarks*:
  gestos que anuncian un punto estructural, como el trino antes de la cadencia o la pausa antes de
  la reexposición.

**Resultados en la forma global.** Piezas breves muy convincentes, como corales e inventions, y obras
largas «a la manera de» Mozart o Rajmáninov. En una prueba célebre en la Universidad de Oregón (1997),
el público tomó una pieza de EMI por Bach auténtico y una del compositor Steve Larson por la de la
máquina (la cuenta Hofstadter en *Virtual Music*). La forma larga funciona porque **se hereda**:
viene del esquema de la obra modelo y de las funciones SPEAC, no se inventa.

**Limitaciones.**
- La forma y gran parte del material son prestados: la recombinación está a un paso de la cita.
- Cope **seleccionaba a mano** entre muchas salidas. Parte del mérito es del curador, y no hay una
  evaluación sistemática ni reproducible: es la crítica de Wiggins y de otros.
- No hay desarrollo temático propio. La coherencia es la del original troceado.

**Qué adoptar.**
- **Plan: función por frase (SPEAC o Caplin).** En `[[secciones]]`, una etiqueta de función para
  cada frase: presentación, continuación, cadencial, transición, retransición, coda o, en términos
  de Cope, S/P/E/A/C. `validar_plan.py` puede comprobar que el orden es sintácticamente posible:
  que una retransición vaya antes de un regreso y que una coda no vaya seguida de material nuevo.
- **Plan y analizador: señales formales (*earmarks*).** Toda frontera de sección lleva una señal
  que la anuncia:
  - un pedal de dominante en la retransición;
  - la liquidación del motivo;
  - la cesura media;
  - una fermata;
  - el *standing on the dominant*.

  Es la cura directa de las «transiciones bruscas» (defecto 26), que el inventario tiene pendiente.
  El plan nombra la señal y la novedad de la matriz de autosimilitud (§11) comprueba que la frontera
  se prepara: la novedad sube en una rampa, no de golpe.
- **Proceso: el secreto de Cope era la selección.** Generar varias versiones de los pasajes que
  deciden la forma y elegir (§8), en vez de pulir una sola.
- **Las firmas ya las tenemos**: son las fichas de ADN. La lección de Cope es usarlas como sello, en
  pocos sitios, nunca en fila (defecto 14).

---

## 2. Gramáticas y planificación jerárquica: generar de arriba abajo, «Schenker al revés»

**Qué hace.**
- **GTTM** (Lerdahl y Jackendoff, 1983) describe la escucha tonal con reglas de preferencia en
  cuatro jerarquías: agrupación, métrica, reducción por intervalos de tiempo y reducción
  prolongacional.
- **Gramáticas de armonía.** Steedman (1984) escribió una gramática generativa de las progresiones
  de blues; Rohrmeier (2011), una sintaxis de la armonía tonal en forma de árbol: la tónica se
  prolonga y la dominante la prepara.
- **Kulitta** (Quick y Hudak, 2013) genera de arriba abajo: primero un árbol de funciones armónicas,
  luego los acordes, después la disposición de las voces y, por último, la superficie.
- **El CHORAL de Ebcioğlu** (1988–1990) armoniza corales con unas 350 reglas por capas.
- **Schenker computacional.** Marsden (2010) y Kirlin y Jensen (2015) automatizan sobre todo el
  **análisis**: reducir la superficie hasta la *Urlinie*. Generar al revés significa partir del
  *Ursatz* y aplicar prolongaciones recursivas: notas de paso, bordaduras, arpegiaciones y
  despliegues. Hay prototipos y mucha teoría, pero no un sistema de referencia. Su pariente
  neuronal más logrado es la difusión en cascada de §4.

**Resultados en la forma global.** La jerarquía se garantiza por construcción: las frases cierran,
las cadencias caen donde deben y la armonía tiene dirección. La superficie, en cambio, suele salir
correcta y anodina.

**Limitaciones.** Un árbol expresa **subordinación**, pero no **paralelismo**: no puede decir «este
compás es aquel otro, variado». La propia GTTM deja sin precisar sus reglas de paralelismo. Por eso
las gramáticas producen forma jerárquica sin temas que vuelvan. Además, la probabilidad de cada regla
es difícil de aprender con pocos datos.

**Qué adoptar.**
- **Proceso: ya somos un «Schenker al revés».** Línea de fondo y plan tonal (F2–F4) → particella con
  melodía y bajo (F6) → disminución (`disminucion.md`) → textura (F7). Lo que falta es una
  **compuerta en cada nivel que compruebe que el inferior realiza el superior**. `esqueleto.py`
  (fidelidad del esqueleto) ya lo hace en el modo modelo; habría que extenderlo a todas las obras,
  de modo que las notas estructurales de la particella realicen la línea de fondo del plan y la
  partitura respete la particella.
- **Plan: añadir la capa que a las gramáticas les falta**, la del paralelismo, con etiquetas de
  repetición y su grado de variación (§4 y §11).

---

## 3. Restricciones y plantillas de forma: la estructura prestada

**Qué hace.**
- **Restricciones de Markov** (Pachet y Roy, 2011). Generan con un modelo de Markov local, pero bajo
  restricciones globales: la nota final, la métrica o un patrón obligado. Es la base de Flow
  Machines. En sus canciones, la forma la decidía un músico humano.
- **MorpheuS** (Herremans y Chew, 2017–2019):
  1. detecta los patrones repetidos de una obra plantilla (COSIATEC o SIATECCompress);
  2. los fija como restricciones duras;
  3. elige las alturas con búsqueda de vecindad variable, para que la obra nueva siga un **perfil de
     tensión** prescrito (un modelo de tensión tonal en el espiral de Chew) sobre el ritmo de la
     plantilla.
- **Racchmaninof** (Collins y Laney, 2017). Extrae con SIATEC la estructura repetitiva y fraseológica
  de una obra plantilla: qué tramo repite a cuál y con qué transporte. Después rellena ese mapa con
  un modelo de Markov entrenado en el estilo.
- **El C-RBM de Lattner, Grachten y Widmer** (2016–2018). Muestrea con una máquina de Boltzmann
  convolucional y le impone como restricción la **matriz de autosimilitud** de una plantilla,
  además de su métrica y su tonalidad.

**Resultados en la forma global.** Es la mejor forma larga de la era anterior a los LLM, y por la misma
razón en los tres sistemas: la estructura de repeticiones se copia de una obra real. En las pruebas de
Collins y Laney, oyentes con formación musical seria tuvieron dificultades para distinguir las piezas
de las humanas. Funcionó mejor con los corales de Bach que con las mazurcas de Chopin: cuanto más
larga y retórica la forma, más se nota la máquina.

**Limitaciones.**
- La estructura se presta, no se inventa, y la plantilla decide la calidad.
- La repetición es **literal**: según la revisión de 2024, MorpheuS repite patrones sin desarrollarlos
  y su evaluación de la estructura fue informal.
- El relleno local, de Markov, no sabe adónde va la frase.

**Qué adoptar.**
- **Herramienta y plan: «el mapa de repetición de una obra real» como andamio** (impacto alto). En F1
  se elige una obra del corpus del mismo carácter (`repertorio/corpus.toml`) y se calcula su matriz
  de autosimilitud y su mapa: qué tramos vuelven, con cuánta variación, cuánto material es nuevo y
  dónde caen las fronteras. En F3, la forma del plan reproduce esa **forma de la repetición**, no sus
  notas. Así, `composicion-global.md` §7 deja de ser una lectura a ojo y pasa a ser una medida.
- **Plan: el perfil de tensión ya existe** (`tension` por sección) y el analizador lo compara. Lo que
  añade MorpheuS es usarlo **junto** con el mapa de repetición: la repetición da identidad y la
  tensión, dirección.
- **Evitar su defecto.** Lo que se presta es el lugar de la repetición, no su literalidad. Cada
  regreso del mapa lleva un grado de variación (§11).

---

## 4. Redes neuronales de largo alcance: Music Transformer y sus herederos

**Qué hace.**
- **Music Transformer** (Huang et al., 2018). Una atención relativa que hace barato reconocer «lo
  mismo, más tarde»: genera interpretaciones de piano de alrededor de un minuto que reutilizan
  motivos.
- **MuseNet** (OpenAI, 2019). Un transformer de 72 capas sobre MIDI, con fichas de compositor y de
  instrumento; genera hasta 4 minutos.
- **Pop Music Transformer** (REMI, 2020). Fichas de compás y de posición, que dan regularidad métrica.
- **MusicVAE** (2018). Un decodificador jerárquico, un «director» por compás, para 16 compases
  coherentes.
- **Museformer** (2022). Cada compás atiende en detalle a los compases **1, 2, 4, 8… atrás**, elegidos
  porque son los más parecidos en la estadística del corpus, y al resto solo en resumen. Modela tres
  veces más longitud.
- **MELONS** (2022). Primero predice un **grafo de estructura**: qué compás repite a cuál, o es su
  secuencia rítmica, entre varios tipos de relación. Después genera la melodía condicionada por ese
  grafo.
- **Theme Transformer** (2021). Se condiciona con un tema que debe reaparecer a lo largo de la pieza.
- **StructurePE** (Agarwal et al., 2024). Codifica la posición por estructura (sección y frase) en vez
  de por índice, y mejora la consistencia melódica y estructural.
- **Difusión en cascada para canciones enteras** (Wang, Min y Xia, ICLR 2024). Un lenguaje jerárquico
  en cuatro niveles:
  1. la forma de la canción, de hasta 256 compases;
  2. un *lead sheet* reducido;
  3. el *lead sheet*;
  4. el acompañamiento.

  Cada nivel se genera condicionado por los superiores.
- **Dai, Zhang y Dannenberg** (2020–2021). Analizan la jerarquía de repeticiones de la música pop y
  generan con esa estructura como entrada.

**Resultados en la forma global.**
- La conclusión es unánime: **la estructura explícita gana a la aprendida implícitamente.** Music
  Transformer y MuseNet producen frases locales creíbles, pero derivan pasado el minuto: ninguna
  sección vuelve con sentido.
- Los que condicionan por etiquetas de estructura (MELONS, Dai, la cascada de Wang) obtienen
  repeticiones reconocibles en frases y secciones, y mejores juicios de estructura en las escuchas.
- La cascada es lo más cercano a «componer de arriba abajo»: genera canciones enteras con forma
  identificable.

**Limitaciones.**
- Casi todo es pop o folk, con forma de estrofas (AABA, estrofa y estribillo). La «estructura» se
  reduce a **qué repite a qué**, sin desarrollo, transición retórica ni clímax.
- Las evaluaciones son de fragmentos o de canciones de forma simple.

**Qué adoptar.**
- **Plan: un grafo de relaciones por frase, al estilo de MELONS y Dai** (impacto alto). Cada frase o
  tramo de 4–8 compases declara:
  - su **material** (`a`, `a'`, `b`, `t` de transición, `x` nuevo);
  - **de qué frase sale** (`de = "A:1-8"`);
  - **cómo se transforma**: literal, variada (con qué ejes cambian: ritmo, intervalos, armonía,
    registro, textura), secuencia o nueva.

  La matriz de autosimilitud (§11) comprueba que la obra realiza esas relaciones. Equivale al
  «condicionamiento por estructura» de las redes, solo que lo que se condiciona es el compositor.
- **Proceso y herramienta: las distancias que importan son 1, 2, 4, 8 y 16 compases** (Museformer).
  En F7, al escribir una frase, se miran explícitamente sus «parientes hipermétricos» y se decide la
  relación con ellos. `partitura_texto.py` podría anotar, para cada frase, su pariente más parecido
  y la similitud, para el compositor y para el crítico.
- **Proceso: la cascada de Wang confirma el orden** forma → reducción → melodía y armonía →
  acompañamiento, que es nuestro F3 → F6 → F7. Lo nuevo es la compuerta entre niveles (§2).

---

## 5. Audio: Jukebox, MusicLM, MusicGen y los modelos de canción

**Qué hace.**
- **Jukebox** (OpenAI, 2020) genera audio con VQ-VAE jerárquicos.
- **MusicLM** (Google, 2023) encadena fichas semánticas (w2v-BERT), que dan la coherencia a largo
  plazo, con fichas acústicas, que dan el timbre. Su «modo historia» cambia el texto por tramos.
- **MusicGen** (Meta, 2023) es un solo transformer sobre fichas de EnCodec.
- **Stable Audio 2** (2024) genera hasta unos 4 min 45 s con difusión latente y condicionamiento por
  tiempo.
- Los modelos comerciales de canción organizan la forma con **etiquetas de sección en la letra**
  ([estrofa], [estribillo]).

**Resultados en la forma global.**
- El timbre y el estilo se mantienen coherentes durante minutos. La forma, no: los autores de
  Jukebox reconocen que faltan estructuras grandes, como el estribillo que vuelve.
- Stable Audio 2 afirma una estructura reconocible en lo largo.
- En la práctica, la forma la dan las etiquetas.

**Limitaciones.** Es forma de canción, y no hay desarrollo ni partitura que revisar.

**Qué adoptar.** Poco en lo directo. Confirma lo de §4: lo grueso primero (fichas semánticas o
etiquetas) y lo fino después. Y que la forma, en todos los sistemas que funcionan, **se escribe
como etiquetas antes de generar**.

---

## 6. LLM que componen en notación simbólica (ABC, MusicXML, LilyPond), 2023–2026

**Qué hace.**
- **GPT-4** («Sparks of AGI», 2023). Ya escribía melodías válidas en ABC, con repeticiones, pero con
  armonía pobre.
- **ChatMusician** (2024). LLaMA2 continuado sobre ABC. Los autores dicen que compone piezas
  completas y bien estructuradas, condicionadas por texto, acordes, motivo o forma, mejor que GPT-4.
  Su banco MusicTheoryBench muestra que GPT-4 razona sobre música apenas mejor que el azar.
- **MuPT** (ICLR 2025). Un ABC multipista sincronizado compás a compás (SMT-ABC) y leyes de escala.
  Mide la tasa de repetición: la de MuPT es parecida a la del corpus real, y la de los modelos MIDI,
  mucho menor.
- **NotaGen** (IJCAI 2025). Preentrenado en 1,6 M partituras y ajustado con unas 9.000 obras clásicas
  de 152 compositores, con instrucciones «periodo–compositor–plantilla». Después pasa por **CLaMP-DPO**,
  una optimización por preferencias que premia lo que el modelo CLaMP 2 encuentra parecido al corpus.
  En pruebas A/B gana a los sistemas de referencia.
- **Agentes**:
  - **ComposerX** (2024): GPT-4-turbo con agentes de melodía, armonía, instrumentación y un revisor
    en bucle, en ABC;
  - **ByteComposer** (2024): concepción → borrador → autoevaluación y corrección → selección
    estética;
  - **CoComposer** (2025): cinco agentes.
- **Text2Score** (2026). Un LLM orquestador redacta un **plan compás a compás** (instrumentos,
  tonalidad, compás, armonía) y un modelo generativo escribe el ABC bajo ese plan.
- **Evaluaciones**:
  - Zhou et al. (ISMIR 2024): los LLM fallan en el razonamiento musical de varios pasos sobre una
    pieza entera;
  - **LilyBench** (2026): el LilyPond compilable «sin ejemplos» ya es alcanzable, pero las tareas de
    **estructura** siguen siendo difíciles;
  - Kumar et al. (2026): especializar el modelo en música le hace perder conocimiento previo.

**Resultados en la forma global.**
- Las piezas son casi siempre cortas (melodías de folk de 16–64 compases, de forma AABB) o fragmentos.
  ChatMusician se entrena con segmentos, y eso no representa la estructura larga.
- ComposerX: de las piezas que el propio sistema da por buenas, en torno al 32 % pasan por humanas.
- ByteComposer llega, según profesionales, al nivel de «compositor novel».
- CoComposer reconoce que MusicLM suena mejor.
- Text2Score supera a un marco solo de agentes LLM. Es el dato más claro de que **un plan detallado
  y validado, ejecutado por otro proceso, gana al LLM que lo improvisa todo** (solo se ha leído el
  resumen).

**Limitaciones.**
- El LLM no cuenta bien ni sigue relaciones lejanas leyendo su propia partitura (Zhou et al.).
- Las preferencias del tipo CLaMP-DPO empujan hacia «lo que se parece al corpus»: la media del
  estilo.
- Nadie publica obras clásicas largas con desarrollo evaluadas como tales.

**Qué adoptar.**
- **Herramientas: lo que dependa de contar o comparar lejos, nunca a ojo del LLM.** Las relaciones
  de forma (¿este regreso es variado?, ¿cuánto se parece la coda al principio?) las debe medir una
  herramienta. Es la justificación de §11.
- **Plan: el plan compás a compás funciona** (Text2Score y nuestro `armonia`). Hay que extenderlo a
  la estructura: material y relación por frase (§4).
- **Crítico: los revisores en bucle de ComposerX y ByteComposer dan mejoras modestas.** Sirven más
  como filtro que como motor (§8).
- **Contra la media del estilo**: `huella.py` y `perfil_estilo.py` ya vigilan que no nos alejemos
  del corpus. Falta un aviso de que **nos parecemos demasiado a la media** (§10, S14).

---

## 7. Por qué la música generada carece de forma, y cómo se mide la coherencia larga

**Causas que da la literatura.**
1. **El objetivo es local.** Predecir la siguiente ficha premia lo plausible aquí y ahora; nada premia
   que el compás 60 conteste al 4.
2. **Se entrena con fragmentos y con ventanas de contexto limitadas.** El modelo nunca ve una obra
   entera como unidad (ChatMusician, Jukebox).
3. **El muestreo aleatorio aleja de la copia exacta**, y la repetición exige justo eso. En texto, la
   repetición es un defecto que se penaliza; en música es la base de la forma. Para un LLM de chat
   como Claude, esto sugiere un **sesgo contra repetirse**, aprendido para el texto, que explicaría
   nuestras «células que no vuelven» (defecto 17). Cuando se le pide repetir, en cambio, copia (12).
   Es una hipótesis; la §11 la pone a prueba.
4. **Falta un plan, y el que hay no se comprueba.** Las mejoras de §3–§4 vienen todas de añadirlo.
5. **Se evalúa con fragmentos** (§9), así que el defecto no se castiga.

**Métricas de coherencia a largo plazo.**
- **Matriz de autosimilitud** (Foote, 1999). Se compara cada instante con todos los demás. Las
  diagonales paralelas son repeticiones y los bloques, secciones homogéneas.
- **Curva de novedad** (Foote, 2000). Un núcleo «de tablero de ajedrez» recorre la diagonal; sus
  picos son las fronteras de sección.
- **Mapa de aptitud** (*fitness scape plot*; Müller, Jiang y Grosche, 2013). Para cada tramo posible
  (centro, longitud), mide cuánto de la obra «explica» por sus repeticiones.
  - Wu y Yang (ISMIR 2020) sacan de él el **indicador de estructuralidad**: el máximo de aptitud en
    tramos cortos, medios y largos. Con él demostraron que su Jazz Transformer, pese a una pérdida de
    entrenamiento baja, no tenía estructura larga, mientras que el jazz real sí.
  - Los mismos autores miden la entropía de clases de altura, la consistencia del *groove* y la
    irregularidad de los acordes.
- **Distribuciones de rasgos frente al corpus** (Yang y Lerch, 2020): distancias dentro de cada
  conjunto y entre conjuntos, divergencia y área de solapamiento. Es lo que ya hacen
  `perfil_estilo.py` y `huella.py`.
- **Patrones repetidos simbólicos** (SIA y SIATEC; Meredith, Lemström y Wiggins, 2002). Detectan
  traslaciones de conjuntos de notas, es decir, un motivo transportado.
- **Tasa de repetición** (MuPT) y similitud interna de la pieza.
- **Compresión y tasa de información** (Dubnov): cuanto más comprime una obra, más se repite. Es una
  medida barata, pero no distingue la repetición buena de la mala.
- **Análisis jerárquico de la estructura del pop** (Dai et al., 2020): repeticiones a varias escalas
  y su relación con la melodía, el ritmo y la armonía.

---

## 8. Plan, borrador y revisión con LLM: qué funciona y qué aplana

**Qué hace la literatura de texto largo**, la más cercana a una obra entera:
- **Re3** (2022) y **DOC** (2022) escriben relatos largos con un **esquema jerárquico detallado**,
  que controla cada párrafo, y con revisión. Mejoran la coherencia y la fidelidad al plan en la
  evaluación humana.
- **Self-Refine** (2023): el mismo LLM se critica y reescribe. Mejora muchas tareas en las métricas
  de los autores.

**Qué falla.**
- **La autocorrección sin señal externa no mejora el razonamiento**, y a veces lo empeora (Huang et
  al., 2023). La corrección funciona cuando la crítica se apoya en **herramientas**, como un
  ejecutor de código o un buscador (CRITIC, 2023).
- **Los jueces LLM tienen sesgos** (Zheng et al., 2023):
  - de posición;
  - de longitud;
  - de **autopreferencia**: reconocen su propio estilo y lo prefieren (Panickssery et al., 2024).
- **El ajuste por preferencias reduce la diversidad** (Kirk et al., 2023), y la ayuda de la IA hace
  las obras de distintos autores **más parecidas entre sí**, aunque cada una mejore (Doshi y Hauser,
  *Science Advances*, 2024).
- En música, los bucles de revisión de ComposerX y ByteComposer suben la calidad poco, y su techo
  es el de un compositor novel.

**Nuestra propia experiencia, coherente con lo anterior:**
- tras dos rondas, la crítica «aplana» (por eso hay un máximo de 2 rondas en F9);
- en el Largo v6, el ritmo lombardo que pidió el crítico subió el acierto del falsificador;
- pedir «más variedad» produce **catálogo** (defecto 14);
- dos imitaciones de estilos distintos salieron «hechas por la misma mano» (`huella-del-metodo.md`).

**Qué adoptar.**
- **Crítico: crítica anclada en medidas.** El crítico recibe ya `informe-analisis.md`. Hay que añadir
  el resumen de forma de la autosimilitud (§11): la forma detectada frente a la planeada, los
  regresos literales, el material sin pariente y las fronteras sin preparación. Una mejora global
  propuesta debe citar un dato o un compás.
- **Proceso: alternativas y elección por pares, en vez de pulir en serie** (impacto medio-alto).
  1. Para los 3–4 pasajes que deciden la forma (la transición, la retransición y el regreso, el
     clímax y la coda), F7 escribe 2–3 versiones distintas, cada una con su transformación declarada.
  2. Un juez nuevo las compara **por pares y a ciegas** (cambiando el orden para neutralizar el sesgo
     de posición) frente a la pregunta «¿cuál hace que la obra se oiga más redonda?».

  Elegir no aplana; reescribir sí. Es la etapa de «selección estética» de ByteComposer y el método
  real de Cope.
- **Proceso: una lista protegida.** El crítico ya da «qué conservar». Que quede escrita en el plan
  como `[[protegido]]` (la promesa, la célula, el gesto propio) y que ninguna revisión la toque sin
  licencia. Así la revisión no lima lo singular.
- **Proceso: diversidad entre obras.** `huella.py` debería correr sobre todas nuestras obras, no
  solo sobre las imitaciones, para vigilar la homogeneización.

---

## 9. Evaluación frente a lo humano: las pruebas de Turing musicales

**Qué se ha hecho.**
- **Ariza (2009)** muestra que casi ninguna «prueba de Turing musical» lo es. Son **pruebas de
  discriminación** o encuestas de escucha, sin interrogatorio, y su resultado depende de quién oye y
  de qué fragmento. **Pearce y Wiggins (2001)** propusieron un marco más riguroso, con oyentes
  expertos y fragmentos emparejados.
- **BachBot** (2017), en una prueba en línea con muchos participantes, y **DeepBach** (2017):
  distinguir sus corales de los de Bach costó a la mayoría de los oyentes; los expertos acertaban
  más.
- **EMI**: el episodio de Larson (§1).
- **Racchmaninof**: los oyentes formados distinguían peor los corales que las mazurcas (§3).
- **Yin, Reuben, Stepney y Collins** (*Machine Learning*, 2023). Comparan sistemas con oyentes de
  alto nivel en seis dimensiones (éxito estilístico, placer estético, autorreferencia, melodía,
  armonía y ritmo), con cuartetos clásicos y piano. El mejor sistema neuronal, un Music Transformer,
  **no supera a un modelo de Markov** (MAIA), y **todos quedan claramente por debajo de lo humano**.
  Los fragmentos eran de 30 s.
- **ComposerX**: el 32 % de sus mejores piezas pasa por humano (§6).
- **AI Song Contest** (2020): en la práctica, el trabajo humano de curaduría y montaje decidía.

**Qué delata a la máquina, según estas pruebas.**
- En el fragmento: errores de conducción, armonías sin lógica y ritmo irregular.
- En la obra: que no va a ninguna parte, que nada vuelve o todo vuelve igual, y que no termina.
- Los expertos nombran la falta de **dirección** y de **propósito**.
- La forma corta y reglada (el coral) engaña más que la larga y retórica (la mazurca).

**Qué adoptar.**
- **Proceso: una prueba de forma completa** (impacto alto). El falsificador de H8 usa extractos de
  igual longitud y sin final, a propósito, para medir el estilo, y así no puede ver la redondez. Se
  añadirían dos variantes:
  1. **obra entera frente a obra entera**: nuestra obra frente a una real del mismo carácter y una
     duración parecida, con su final; el juez lee la partitura en texto de las dos;
  2. **solo la forma**: el juez ve únicamente los dos mapas de autosimilitud, o dos particellas
     reducidas, y dice cuál es la obra real y por qué. Si la forma sola delata, el defecto es de
     forma, no de superficie.
- **Escucha del usuario: una pregunta de redondez** en `escucha.md`, del tipo «¿el final cumple lo
  que prometía el principio?» o «¿hubo un momento en que te perdiste?». Hoy las preguntas son de
  gusto y enganche.

---

## 10. Qué delata a la música hecha por máquina: síntomas medibles

Comparados con `inventario-defectos.md` (número de defecto en la columna «Inv.»). «Tenemos» indica si
alguna herramienta lo mide ya.

| # | Síntoma | Cómo se mide | Fuente | Inv. | Tenemos |
|---|---|---|---|---|---|
| S1 | **Falta de repetición a gran escala**: nada vuelve, la obra deriva | Indicador de estructuralidad (máximo del mapa de aptitud) en tramos de 2–8, 8–16 y > 16 compases | Wu y Yang 2020; Jukebox | — (lo contrario de nuestro caso) | no |
| S2 | **Repetición literal**: copiar y pegar | % de compases cuyo mejor antecedente (a ≥ 2 compases) tiene similitud ≥ 0,95 en todos los rasgos | MorpheuS (crítica); Racchmaninof | 12, 15 | en parte: `[regreso]`, solo calco exacto de 4 compases |
| S3 | **Falta de repetición variada**: la banda media vacía | % de compases cuyo mejor antecedente está entre 0,6 y 0,95 | Bhandari y Colton 2024 (el desarrollo, sin resolver) | 17 (local), «siempre lo mismo» | no |
| S4 | **Deriva temática**: secciones sin parentesco con la idea germinal | Similitud de cada sección con la frase inicial en ritmo e intervalos (presencia del germen) | Theme Transformer; Schoenberg | 17; `tematico.md` (solo en el plan) | no |
| S5 | **Fronteras sin contraste o sin preparación** | Altura del pico de novedad en cada frontera del plan (bajo: B no contrasta; muy alto y sin rampa: brusca) | Foote 2000 | **10 y 26, los dos pendientes** | no |
| S6 | **Proporciones cuadradas**: fronteras y cadencias cada 4/8 exactos | Distribución de longitudes de los tramos entre picos de novedad y cadencias | GTTM; Rothstein | 11 | en parte: en el plan |
| S7 | **Alturas erráticas** | Entropía de clases de altura por tramo y su variación | Wu y Yang 2020 | — | no (no es nuestro problema) |
| S8 | **Groove** errático o, al revés, en rejilla | Similitud de ataques entre compases (*grooving similarity*): en las redes, demasiado baja; en nosotros, demasiado alta | Wu y Yang 2020 | 5, 16 | en parte: `[bajo]`, molde de compás |
| S9 | **Armonía sin lógica** o catálogo de colores | Irregularidad de acordes; colores por 8 compases | Wu y Yang 2020 | 14 | sí: `[catálogo]` |
| S10 | **Sin arco de tensión**: clímax plano o puntual | Curva de tensión (modelo espiral de Herremans y Chew; nuestra curva) | MorpheuS | 20, 21 | en parte (20 pendiente) |
| S11 | **Final que no termina**, o una coda que repite | Novedad y similitud en la coda: ¿liquida, es decir, acorta células y pierde rasgos, o repite? | Pruebas de escucha (§9) | 15 | no |
| S12 | **Textura en plantilla** | Racha de figura igual | — | 7 | sí: `[acompañamiento]` |
| S13 | **Copia local** del corpus | Informe de originalidad: n-gramas compartidos | Yin et al. 2021 | 19 | sí: `no_copia.py` |
| S14 | **La media del estilo**: lo genérico, «el catálogo del género» | Distancia al centroide del corpus anormalmente **pequeña** y distancia entre nuestras obras pequeña | Yang y Lerch 2020; Doshi y Hauser 2024 | 23; «de catálogo» | en parte: `huella.py`, solo en las imitaciones |
| S15 | **Interpretación mecánica** | Velocidades y tempo fijos | — | (sonido) | sí: `interpretar.py` |

**Lectura.**
- Los síntomas S1 y S7, típicos de las redes, no son los nuestros: el plan nos protege de ellos.
- Los nuestros son S2, S3, S4, S5 y S11. **Todos son medibles con una sola herramienta**, la matriz de
  autosimilitud con su curva de novedad.
- La matriz cubre, además, los dos defectos pendientes del inventario que nadie mide: la sección B
  que no contrasta (10) y las transiciones bruscas (26).

---

## 11. Matriz de autosimilitud: conviene construirla, y así

### ¿Conviene?

**Sí**, con una condición previa de validación.

Lo que ya tenemos mide la forma solo en dos puntos:
- `[regreso]`, el calco exacto de 4 compases;
- las células de 4 notas que reaparecen, que es una medida local.

Nada mide el **grado** de parecido entre tramos lejanos, que es justo lo que separa el regreso
calcado, el variado y el ajeno. La matriz:
- da un mapa de la forma **real** que se compara con la forma **planeada**;
- sirve al crítico como dato y al usuario como imagen (una «radiografía» de la obra);
- es la herramienta que tienen en común los tres sistemas con mejor forma (§3) y la métrica estándar
  de estructura (§7).

Es barata: ≤ 200 compases dan una matriz de 200 × 200, y el mapa de aptitud de O(N³) tarda segundos.

**Riesgo.** Que pase como con `esquemas.py` y no discrimine entre nuestras obras y las reales. Por eso
las hipótesis se registran antes de medir (como en `memorabilidad-temas.md`). Si ninguna discrimina,
la herramienta se queda como **comprobación del plan** (¿la obra hace lo que el plan dice?) y como
imagen, sin umbrales de aviso.

### Hipótesis preregistradas (antes de mirar los datos)

- **H1** (la banda media): nuestras obras tienen **más** compases en la banda literal (≥ 0,95) y en
  la nueva (< 0,6), y **menos** en la variada (0,6–0,95), que las obras del corpus del mismo carácter.
- **H2** (las fronteras): en nuestras obras, los picos de novedad en las fronteras del plan son más
  extremos que en el corpus: o muy bajos (no contrasta) o muy altos y sin rampa previa (brusco).
- **H3** (el desarrollo): el índice de desarrollo (abajo) es menor en nuestras obras.
- **H4** (el germen): la presencia de la frase inicial cae más deprisa sección a sección en las
  nuestras.

Éxito: separación con un tamaño de efecto claro (como en `calibracion-h9.md`: nuestras obras fuera
del rango del corpus, o en su extremo). Se calibra por separado lo lento y lo rápido.

### Diseño de `herramientas/autosimilitud.py`

**Entrada.** Los eventos de LilyPond que ya extraen `perfil_estilo.py` y el analizador. La melodía y
el bajo, por los nombres de pentagrama del plan o de `corpus.toml`.

**Unidad.** El compás, con la opción de 2 compases en lo rápido de compás breve (2/4, 3/8) y de medio
compás en lo muy lento.

**Rasgos por unidad.** Cada uno da su propia matriz, con similitud entre 0 y 1:
| Rasgo | Vector | Similitud |
|---|---|---|
| `mel` (intervalos) | Secuencia de intervalos de la voz superior, independiente del transporte | 1 − distancia de edición normalizada; el coste de sustituir un intervalo crece con la diferencia en semitonos |
| `rit` (ritmo) | Ataques de la melodía y de todas las voces, en una rejilla de 1/48 de compás | Jaccard |
| `arm` (armonía) | Croma de 12 clases de altura ponderado por duración, absoluto y también relativo a la tónica de su sección (para reconocer un regreso en otra tonalidad) | Coseno |
| `baj` (bajo) | Intervalos del bajo, más el ritmo del bajo | Como `mel` |
| `tex` (textura) | Número de voces, ámbito, densidad de ataques y registro medio de cada mano | 1 − distancia normalizada |

La matriz combinada `S` es la media ponderada de las cinco. **Realce de trayectorias**: se promedia a
lo largo de las diagonales en ventanas de 2 y 4 compases, de modo que las franjas de frase destaquen
sobre las coincidencias sueltas (Müller).

**Medidas.**
1. **Mejor antecedente de cada compás.** Para el compás *i*, es el máximo de `S[i, j]` con
   *j* ≤ *i* − 2; da el histograma por bandas literal, variada y nueva (H1). Se dibuja también como
   curva en el tiempo: «¿de dónde viene cada compás?».
2. **Índice de desarrollo.** El % de compases cuyo mejor antecedente es alto en un rasgo (≥ 0,8 en
   `rit` o en `mel`) y bajo en otro (≤ 0,5): el mismo ritmo con otros intervalos, el mismo contorno
   con otro ritmo, la misma melodía con otra armonía. Es la «variación que desarrolla» hecha número
   (H3).
3. **Estructuralidad** (Wu y Yang). El máximo del mapa de aptitud de `S` en tramos de 2–8, 8–16 y
   > 16 compases.
4. **Novedad** (Foote). Núcleo de tablero de 4 y de 8 compases, con estas medidas:
   - los picos frente a las fronteras del plan, con ±1 compás de tolerancia;
   - la altura del pico en cada frontera;
   - la **rampa**: la pendiente de la novedad en los 2–4 compases previos (H2).

   Cubre los defectos 10 y 26.
5. **Presencia del germen.** La similitud media de cada sección con los compases 1–4 (o con la frase
   de la idea germinal que declare el plan), en `mel` y `rit` (H4).
6. **Forma inferida frente a la planeada.**
   - Los tramos entre picos de novedad se agrupan por su similitud mutua, y salen las letras (A, A′,
     B…).
   - Si el plan declara el material y la relación de cada frase (§4: `material = "a'"`,
     `de = "A:1-8"`, `cambia = ["ritmo", "registro"]`), se comprueba que se cumple.
   - Aviso `[forma]` cuando el plan dice «variada» y la obra es literal (≥ 0,95) o ajena (< 0,6); o
     cuando dice que cambia el ritmo y `rit` sigue en ≥ 0,9.

**Salidas.**
- `salida/<obra>/autosimilitud.png`: cuatro paneles (combinada, `mel`, `rit`, `arm`) con las líneas de
  sección del plan, la curva de novedad debajo y la del mejor antecedente. Claude puede leer el PNG,
  y el usuario lo ve como radiografía.
- `salida/<obra>/autosimilitud.md`, en texto para el crítico:
  - la forma inferida;
  - las tablas de bandas por sección;
  - los regresos detectados (tramo, origen, similitud por rasgo, transporte);
  - las fronteras con su novedad y su rampa;
  - la presencia del germen.

**Subcomandos.**
```powershell
python herramientas/autosimilitud.py obra obras/<carpeta>/<slug>.ly --plan obras/<carpeta>/plan.toml
python herramientas/autosimilitud.py corpus repertorio/corpus.toml          # medidas del corpus
python herramientas/autosimilitud.py calibrar repertorio/corpus.toml obras/  # H1–H4, informe en docs/investigacion/
python herramientas/autosimilitud.py modelo <id-del-corpus>                 # mapa de repetición de una obra real para F1/F3
```

**Pruebas** (`herramientas/pruebas/`). Tres partituras sembradas sobre el mismo material: ABA literal,
A–A′–B–A″ variada y una obra sin repeticiones. Las medidas deben ordenarlas: banda literal, banda
variada y estructuralidad. Una cuarta, con una frontera sin preparación, debe dar el pico sin rampa.

**Integración por etapas.**
1. **Herramienta y calibración** con las 19 obras reales y las nuestras (`docs/investigacion/`).
2. Si H1–H4 discriminan, avisos en `analizar.py` (como `analisis_global`, en su try/except) con
   umbrales de la calibración.
3. **Plan**: `material`, `de` y `cambia` por frase en `[[secciones]]` (o en una tabla `[[frases]]`),
   con su comprobación en `validar_plan.py`, aunque no discriminen.
4. **F1 y F3**: el subcomando `modelo` da el mapa de repetición de la obra real elegida, y el plan
   reproduce sus bandas y proporciones (§3).
5. **F9**: `autosimilitud.md` va al crítico junto a `informe-analisis.md`.

**Cautelas.**
- **Repeticiones del corpus.** Las fuentes de Mutopia pueden llevar `\repeat volta`, y hay que
  comprobar que el extractor de eventos las desdobla, porque si no, el corpus parecerá menos
  repetitivo de lo que es.
- **Anacrusas.** Desplazan la rejilla de compases. Se resuelve alineando por el primer tiempo fuerte.
- **La similitud no es la función.** Un regreso en la dominante y otro en la tónica solo se
  distinguen en `arm` absoluto, y la matriz no dice si una variación es **buena**. Es un
  diagnóstico, no una nota.
- **Muestras pequeñas.** Las obras de 40 compases dan pocas fronteras. Las medidas por compás (bandas
  y desarrollo) son más estables que las de frontera.
- **Lo rápido y lo lento** se calibran aparte: una tarantela repite más en literal que un largo.

**Coste estimado.** De 400 a 600 líneas, reutilizando los lectores de eventos, el manifiesto del
corpus y las pruebas sembradas. Un día de trabajo, más la calibración.

---

## 12. Qué adoptar, por orden de impacto

| # | Idea | Dónde | De dónde sale |
|---|---|---|---|
| 1 | **Etiquetas de forma con su grado de variación** (`material`, `de`, `cambia` por frase) y **comprobación de que la obra las realiza** con la matriz de autosimilitud | plan + `validar_plan` + `autosimilitud.py` + analizador | MELONS, Dai, cascada de Wang, Text2Score, StructurePE |
| 2 | **Prestar el mapa de repetición de una obra real** del mismo carácter (bandas, fronteras, proporciones), nunca sus notas | F1/F3 + `autosimilitud.py modelo` | Racchmaninof, MorpheuS, Lattner; Cope |
| 3 | **Llenar la banda media**: cada regreso es «A + lista de cambios» declarada (qué eje cambia), ni copiado ni nuevo; índice de desarrollo y presencia del germen medidos | regla de F7 + herramienta | Bhandari y Colton; sesgo antirrepetición del LLM (§7) |
| 4 | **Fronteras preparadas**: una señal formal nombrada en el plan para cada frontera (retransición, liquidación, pedal) y la rampa de novedad medida; cubre los defectos 10 y 26 | plan + herramienta | *earmarks* y SPEAC de Cope; Foote |
| 5 | **Probar la forma entera**: un falsificador de obra completa y uno «solo la forma» (mapas o particellas), y una pregunta de redondez en la escucha | proceso F9–F11 | Ariza; Yin et al.; Collins y Laney (lo largo delata más) |
| 6 | **Revisar eligiendo, no puliendo**: 2–3 versiones de los pasajes de forma, juicio por pares a ciegas, crítica anclada en datos y una lista protegida | F7/F9 + crítico | CRITIC, Huang et al., sesgos del juez; ByteComposer; Cope |
| 7 | **Compuerta entre niveles**: la particella realiza la línea de fondo y la partitura realiza la particella (`esqueleto.py` para todas las obras) | F6–F8 | Gramáticas, Schenker al revés, cascada |
| 8 | **Vigilar la media del estilo**: `huella.py` sobre todas nuestras obras y aviso si nos parecemos demasiado al centroide | herramienta | Yang y Lerch; Doshi y Hauser; CLaMP-DPO |

---

## Fuentes

**EMI y Cope**
- D. Cope, *Computers and Musical Style*, A-R Editions, 1991; *Experiments in Musical Intelligence*,
  A-R Editions, 1996; *Virtual Music: Computer Synthesis of Musical Style*, MIT Press, 2001 (con el
  ensayo de D. Hofstadter sobre la prueba de Oregón); *Computer Models of Musical Creativity*, MIT
  Press, 2005.
- G. A. Wiggins, reseña de *Computer Models of Musical Creativity*, *Literary and Linguistic
  Computing* 23(1), 2008 (crítica de la evaluación de EMI).

**Gramáticas y jerarquía**
- F. Lerdahl y R. Jackendoff, *A Generative Theory of Tonal Music*, MIT Press, 1983.
- M. Steedman, «A generative grammar for jazz chord sequences», *Music Perception* 2(1), 1984.
  DOI 10.2307/40285282.
- M. Rohrmeier, «Towards a generative syntax of tonal harmony», *Journal of Mathematics and Music*
  5(1), 2011. DOI 10.1080/17459737.2011.573676.
- D. Quick y P. Hudak, «Grammar-based automated music composition in Haskell», FARM 2013.
  DOI 10.1145/2505341.2505345.
- K. Ebcioğlu, «An expert system for harmonizing chorales in the style of J. S. Bach», *Journal of
  Logic Programming* 8, 1990. DOI 10.1016/0743-1066(90)90055-A.
- A. Marsden, «Schenkerian analysis by computer: a proof of concept», *Journal of New Music Research*
  39(3), 2010. DOI 10.1080/09298215.2010.503898.
- P. B. Kirlin y D. D. Jensen, «Using supervised learning to uncover deep musical structure», AAAI 2015.

**Restricciones y plantillas**
- F. Pachet y P. Roy, «Markov constraints: steerable generation of Markov sequences», *Constraints*
  16, 2011. DOI 10.1007/s10601-010-9101-4.
- D. Herremans y E. Chew, «MorpheuS: generating structured music with constrained patterns and
  tension», *IEEE Trans. Affective Computing*, 2019. arXiv:1812.04832. DOI 10.1109/TAFFC.2017.2737984.
- T. Collins y R. Laney, «Computer-generated stylistic compositions with long-term repetitive and
  phrasal structure», *Journal of Creative Music Systems* 1(2), 2017. DOI 10.5920/JCMS.2017.02.
- T. Collins, R. Laney, A. Willis y P. Garthwaite, «Developing and evaluating computational models of
  musical style», *AI EDAM* 30(1), 2016. DOI 10.1017/S0890060414000687.
- S. Lattner, M. Grachten y G. Widmer, «Imposing higher-level structure in polyphonic music
  generation using convolutional restricted Boltzmann machines and constraints», *Journal of Creative
  Music Systems*, 2018. arXiv:1612.04742.
- D. Meredith, K. Lemström y G. A. Wiggins, «Algorithms for discovering repeated patterns in
  multidimensional representations of polyphonic music», *Journal of New Music Research* 31(4), 2002.
  DOI 10.1076/jnmr.31.4.321.14162.

**Redes neuronales simbólicas y estructura**
- C.-Z. A. Huang et al., «Music Transformer», ICLR 2019. arXiv:1809.04281.
- C. Payne, «MuseNet», OpenAI, 2019. https://openai.com/index/musenet/
- Y.-S. Huang y Y.-H. Yang, «Pop Music Transformer», ACM MM 2020. arXiv:2002.00212.
- A. Roberts et al., «A hierarchical latent vector model for learning long-term structure in music»
  (MusicVAE), ICML 2018. arXiv:1803.05428.
- B. Yu et al., «Museformer: Transformer with fine- and coarse-grained attention for music
  generation», NeurIPS 2022. arXiv:2210.10349.
- Y. Zou et al., «MELONS: generating melody with long-term structure using transformers and structure
  graph», ICASSP 2022. arXiv:2110.05020.
- Y.-J. Shih et al., «Theme Transformer: symbolic music generation with theme-conditioned
  transformer», *IEEE Trans. Multimedia*, 2022. arXiv:2111.04093.
- M. Agarwal, C. Wang y G. Richard, «Structure-informed positional encoding for music generation»,
  ICASSP 2024. arXiv:2402.13301 (y F-StrIPE, arXiv:2502.10491).
- Z. Wang, L. Min y G. Xia, «Whole-song hierarchical generation of symbolic music using cascaded
  diffusion models», ICLR 2024. arXiv:2405.09901. Código: https://github.com/ZZWaang/whole-song-gen
- S. Dai, Z. Zhang y R. B. Dannenberg, «Automatic analysis and influence of hierarchical structure
  on melody, rhythm and harmony in popular music», 2020. arXiv:2010.07518.
- S. Dai, X. Ma, Y. Wang y R. B. Dannenberg, «Personalized popular music generation using imitation
  and structure», 2021. arXiv:2105.04709.
- K. Bhandari y S. Colton, «Motifs, phrases, and beyond: the modelling of structure in symbolic music
  generation», EvoMUSART 2024. arXiv:2403.07995. DOI 10.1007/978-3-031-56992-0_3.

**Audio**
- P. Dhariwal et al., «Jukebox: a generative model for music», 2020. arXiv:2005.00341.
- A. Agostinelli et al., «MusicLM: generating music from text», 2023. arXiv:2301.11325.
- J. Copet et al., «Simple and controllable music generation» (MusicGen), NeurIPS 2023. arXiv:2306.05284.
- Z. Evans et al., «Long-form music generation with latent diffusion» (Stable Audio 2), 2024.
  arXiv:2404.10301.

**LLM en notación simbólica**
- S. Bubeck et al., «Sparks of artificial general intelligence: early experiments with GPT-4», 2023.
  arXiv:2303.12712.
- R. Yuan et al., «ChatMusician: understanding and generating music intrinsically with LLM», Findings
  of ACL 2024. arXiv:2402.16153.
- X. Qu et al., «MuPT: a generative symbolic music pretrained transformer», ICLR 2025. arXiv:2404.06393.
- Y. Wang, S. Wu et al., «NotaGen: advancing musicality in symbolic music generation with large
  language model training paradigms», IJCAI 2025. arXiv:2502.18008.
- Z. Zhou et al., «Can LLMs "reason" in music? An evaluation of LLMs' capability of music
  understanding and generation», ISMIR 2024. arXiv:2407.21531.
- Q. Deng et al., «ComposerX: multi-agent symbolic music composition with LLMs», ISMIR 2024.
  arXiv:2404.18081.
- X. Liang et al., «ByteComposer: a human-like melody composition method based on language model
  agent», 2024. arXiv:2402.17785.
- P. Xing, A. Plaat y N. van Stein, «CoComposer: LLM multi-agent collaborative music composition»,
  2025. arXiv:2509.00132.
- K. Bhandari et al., «Text2Score», 2026. arXiv:2605.13431 (solo se ha leído el resumen).
- M. Spanio et al., «Can LLMs understand LilyPond? A benchmark for symbolic music generation and
  understanding» (LilyBench), Ital-IA 2026. arXiv:2606.08722.
- D. Kumar, E. Karystinaios, G. Widmer y M. Schedl, «How far can pretrained LLMs go in symbolic
  music?», NLP4MusA 2026. arXiv:2601.22764.
- ABC-Eval, 2025. arXiv:2509.23350.

**Métricas de estructura y evaluación**
- S.-L. Wu y Y.-H. Yang, «The Jazz Transformer on the front line: exploring the shortcomings of
  AI-composed music through quantitative measures», ISMIR 2020. arXiv:2008.01307.
- L.-C. Yang y A. Lerch, «On the evaluation of generative models in music», *Neural Computing and
  Applications* 32, 2020. DOI 10.1007/s00521-018-3849-7.
- J. Foote, «Visualizing music and audio using self-similarity», ACM Multimedia 1999.
  DOI 10.1145/319463.319472.
- J. Foote, «Automatic audio segmentation using a measure of audio novelty», IEEE ICME 2000.
  DOI 10.1109/ICME.2000.869637.
- M. Müller, N. Jiang y P. Grosche, «A robust fitness measure for capturing repetitions in music
  recordings with applications to audio thumbnailing», *IEEE TASLP* 21(3), 2013.
  DOI 10.1109/TASL.2012.2227732.
- O. Nieto et al., «Audio-based music structure analysis: current trends, open challenges, and
  applications», *TISMIR* 3(1), 2020. DOI 10.5334/tismir.54.
- S. Dubnov, G. Assayag y A. Cont, «Audio oracle analysis of musical information rate», IEEE ICSC
  2011. DOI 10.1109/ICSC.2011.106.
- Z. Yin, F. Reuben, S. Stepney y T. Collins, «Deep learning's shallow gains: a comparative evaluation
  of algorithms for automatic music generation», *Machine Learning* 112, 2023.
  DOI 10.1007/s10994-023-06309-w.
- Z. Yin, F. Reuben, S. Stepney y T. Collins, «"A good algorithm does not steal – it imitates": the
  originality report as a means of measuring when a music generation algorithm copies too much»,
  EvoMUSART 2021. DOI 10.1007/978-3-030-72914-1_24.
- C. Ariza, «The interrogator as critic: the Turing test and the evaluation of generative music
  systems», *Computer Music Journal* 33(2), 2009. DOI 10.1162/comj.2009.33.2.48.
- M. Pearce y G. Wiggins, «Towards a framework for the evaluation of machine compositions», AISB 2001.
- F. Liang, M. Gotham, M. Johnson y J. Shotton, «Automatic stylistic composition of Bach chorales
  with deep LSTM» (BachBot), ISMIR 2017.
- G. Hadjeres, F. Pachet y F. Nielsen, «DeepBach: a steerable model for Bach chorales generation»,
  ICML 2017. arXiv:1612.01010.
- C.-Z. A. Huang et al., «AI Song Contest: human-AI co-creation in songwriting», ISMIR 2020.
  arXiv:2010.05388.
- J.-P. Briot, G. Hadjeres y F. Pachet, «Deep learning techniques for music generation – a survey»,
  2017. arXiv:1709.01620.
- S. Ji, J. Luo y X. Yang, «A comprehensive survey on deep music generation», 2020. arXiv:2011.06801.

**Plan, revisión y juicio con LLM**
- K. Yang et al., «Re3: generating longer stories with recursive reprompting and revision», EMNLP
  2022. arXiv:2210.06774.
- K. Yang et al., «DOC: improving long story coherence with detailed outline control», ACL 2023.
  arXiv:2212.10077.
- A. Madaan et al., «Self-Refine: iterative refinement with self-feedback», NeurIPS 2023.
  arXiv:2303.17651.
- J. Huang et al., «Large language models cannot self-correct reasoning yet», ICLR 2024.
  arXiv:2310.01798.
- Z. Gou et al., «CRITIC: large language models can self-correct with tool-interactive critiquing»,
  ICLR 2024. arXiv:2305.11738.
- L. Zheng et al., «Judging LLM-as-a-judge with MT-Bench and Chatbot Arena», NeurIPS 2023.
  arXiv:2306.05685.
- A. Panickssery, S. R. Bowman y S. Feng, «LLM evaluators recognize and favor their own
  generations», NeurIPS 2024. arXiv:2404.13076.
- R. Kirk et al., «Understanding the effects of RLHF on LLM generalisation and diversity», ICLR 2024.
  arXiv:2310.06452.
- A. R. Doshi y O. P. Hauser, «Generative AI enhances individual creativity but reduces the collective
  diversity of novel content», *Science Advances* 10(28), 2024. DOI 10.1126/sciadv.adn5290.
