# El oficio de la forma: cómo se construye una obra entera, de la frase a la arquitectura

> Investigación del 14-12-2026. Encargo: reunir el oficio completo de la forma, para obras «redondas»
> de 2 a 5 minutos, y no parches sobre nuestras partituras. Motivo: un crítico a ciegas nos puso un 3,9
> frente al 4,0–4,5 de Beethoven. Las obras suenan correctas, pero no redondas.
>
> **Lo que ya sabíamos no se repite aquí.** Se da por leído lo que está en `references/forma.md`
> (unidades, oración y período, formas para piezas breves, regreso variado, cadencias, «transiciones
> que se oyen venir»), en `references/composicion-global.md` (*Grundgestalt*, promesa, línea de fondo,
> hipermetro básico, matriz de contraste, particella, modelado) y en `references/esquemas-de-frase.md`
> (esquemas galantes, partimento, la tabla de Caplin con híbridos, extensión, expansión, compresión,
> elisión, cadencia evitada y *one more time*). Este documento va **por encima** de eso: las funciones
> formales como herramienta de diseño, lo apretado y lo laxo, las rotaciones y los puntos de llegada,
> el ritmo de frase de Rothstein y Krebs, la retransición y la coda como oficio, las proporciones
> medidas en nuestro corpus y el *becoming*.
>
> **Formato de cada técnica.** *Qué es* · *Receta* (paso a paso) · *Ejemplo real* (obra y compases) ·
> *Error que evita* · *Cómo se mide*. Los compases del corpus (Beethoven, op. 13, III; op. 79, III;
> Dvořák, op. 75 n.º 1; Mendelssohn, op. 16 n.º 2) se han comprobado con
> `herramientas/partitura_texto.py` sobre `repertorio/corpus/`. Los demás ejemplos vienen de la
> bibliografía (§ Fuentes); cuando el número de compás es aproximado, se dice.
>
> **Abreviaturas.** Las de `forma.md` §8 (CAP, CAI, SC, CR, PL), y además: **MC** = cesura media;
> **EEC** = cierre esencial de la exposición; **ESC** = cierre estructural esencial; **P, TR, S, C**
> = zonas de tema principal, transición, tema secundario y cierre (Hepokoski y Darcy); **ECP** =
> progresión cadencial expandida; **RT** = retransición; **⇒** = «se convierte en» (Schmalfeldt).

---

## Índice

- **I. Funciones formales** — T1–T6
- **II. Cómo se crean el inicio, el medio y el final** — T7–T10
- **III. Expansión y compresión** — T11–T15
- **IV. Ritmo de frase e hipermetro** — T16–T18
- **V. Evitar la cuadratura sin perder la claridad** — T19
- **VI. Transiciones, retransiciones y modulación** — T20–T23
- **VII. Teoría de la sonata aplicada a piezas breves** — T24–T26
- **VIII. El *becoming* y la transformación** — T27–T28
- **IX. Codas** — T29–T31
- **X. Proporciones** — T32–T33
- **XI. Tópicos y dramaturgia** — T34–T35
- **XII. Formas románticas: ternaria grande, rondó y piezas de carácter** — T36–T37
- **XIII. Método de trabajo: el orden de las decisiones (2–5 minutos)**
- **XIV. Comprobaciones medibles: resumen para el analizador**
- **Fuentes**

---

## I. Funciones formales

La idea central de Caplin: lo que hace que algo suene a *tema*, a *transición* o a *coda* no es su
melodía, sino **la función temporal que expresa**, es decir, si suena a comienzo, a medio o a final.
Y esas funciones se expresan con medios concretos: la armonía, la agrupación, el ritmo de superficie
y la textura. Para el compositor esto es una caja de herramientas: si una sección «no suena a
transición», es porque le faltan las señales de la función «medio».

### T1. Las funciones temporales en todos los niveles

- **Qué es.** Toda unidad cumple una de tres funciones: **inicio**, **medio** o **final**. Hay dos
  más, de **marco**: **antes del comienzo** (introducción, compases de acompañamiento antes del tema)
  y **después del final** (codetta, coda). Y esto ocurre a la vez en todos los niveles:
  - en la frase: idea básica (inicio) · continuación (medio) · cadencia (final);
  - en el tema: presentación · continuación · cadencial, o antecedente · consecuente;
  - en la sección: tema principal · transición · tema secundario · cierre;
  - en la obra: exposición (inicio) · desarrollo o episodio (medio) · reexposición (final), más
    introducción (antes) y coda (después).

  Una sección B es «medio» en el nivel de la obra, pero dentro tiene su propio inicio, medio y final.
  Las funciones se anidan.
- **Receta.**
  1. Antes de escribir, en el plan, etiqueta cada sección con su función en el nivel de la obra.
  2. Dentro de cada sección, etiqueta sus frases con su función en el nivel de la sección.
  3. Dentro de cada frase, marca dónde están el inicio (idea básica), el medio (fragmentación o
     secuencia) y el final (cadencia).
  4. Comprueba que ninguna unidad tenga solo inicio: una frase que repite su idea básica tres veces
     sin continuación no tiene medio ni final.
  5. Comprueba que el nivel de la obra también tenga sus tres funciones: si la sección B es tan
     estable como A, la obra no tiene medio.
- **Ejemplo real.** Beethoven, Sonata op. 13, III (rondó, 210 compases, en el corpus). En el nivel de
  la obra: estribillo (cc. 1–17, inicio) · transición (cc. 18–24, medio) · episodio B en mi♭
  (cc. 25–57) · RT sobre sol (cc. 58–61) · estribillo (cc. 62–78) · episodio C en la♭ (cc. 79–106) ·
  RT larga (cc. 107–120) · estribillo (cc. 121–134) · B en do mayor (cc. 135–170) · estribillo
  (cc. 171–182) · coda (cc. 182–210, después del final). Dentro del estribillo, la 1.ª frase cierra en
  el c. 8 y la 2.ª en el c. 17, en *f*. Cada nivel tiene su inicio, su medio y su final.
- **Error que evita.** Secciones «de contenido» sin función: todo suena a presentación, nada a
  camino ni a llegada. Es el «correcto pero sin dirección» de nuestras críticas.
- **Cómo se mide.** Con el plan: cada sección y cada frase deben tener el campo `funcion`. Con las
  notas: ver las señales de T2. Una sección «medio» sin ninguna señal de medio es un aviso.

### T2. Las señales de cada función (cómo se *expresa*, no solo cómo se *nombra*)

- **Qué es.** Caplin muestra que las funciones tienen síntomas medibles:

  | Señal | Inicio | Medio | Final |
  |---|---|---|---|
  | Armonía | prolongación de tónica (I–V–I, pedal de 1) | secuencia, ritmo armónico rápido, tonalidad inestable, pedal de 5 | progresión cadencial: (I6) – predominante – V – I |
  | Agrupación | unidades de 2 compases enteras, que se repiten | fragmentación: 1, ½ compás | unidad que se cierra; luego, unidades post-cadenciales cortas |
  | Ritmo de superficie | el de la idea, estable | se acelera, o aparece un ritmo motor | se frena o se fija (trino, nota larga) |
  | Melodía | perfil característico, motivo completo | motivo troceado, secuencia, notas repetidas | fórmulas convencionales (escala descendente 3–2–1, trino) |
  | Textura | acompañamiento estable | se espesa o cambia de figura; diálogo | homofonía clara; tutti; cesura después |

  En el clasicismo las señales van juntas. En el romanticismo se separan: una frase puede tener
  armonía de final y agrupación de inicio, y ahí está buena parte de su ambigüedad expresiva (T27).
- **Receta.** Para que una sección cumpla su función, pon en ella **al menos tres** de las señales
  de su columna. Para que suene ambigua a propósito, mezcla dos columnas, pero solo en un sitio de la
  obra.
- **Ejemplo real.** Op. 13, III: el estribillo (cc. 1–8) prolonga la tónica con un bajo que arpegia
  do menor; la transición (cc. 18–24) arranca con un acorde de séptima sobre si♭ en *fp* (c. 18) y
  avanza por modelo y secuencia: el V4/2 de fa menor resuelve en un arpegio que sube (cc. 18–19), y
  el mismo gesto vuelve un tono más abajo, hacia mi♭ (cc. 22–23). Acaba en una escala que baja de
  la♭5 a la♭4 sobre el V7 de mi♭ (c. 24). Son tres señales de medio a la vez: armonía, secuencia y
  dirección.
- **Error que evita.** La transición que «suena a otro tema», con su idea básica, su repetición y su
  cadencia, y sin las señales de medio. Es nuestro defecto 26 («secciones yuxtapuestas»).
- **Cómo se mide.** Por sección:
  - % de compases con bajo en la tónica (inicio > 50 %, medio < 30 %);
  - cambios de acorde por compás (el medio, más alto);
  - longitud media de las unidades melódicas (el medio, más corta);
  - cadencias por tipo.

  Todo sale del fichero de eventos y del cifrado del plan.

### T3. Apretado frente a laxo: el mapa de laxitud

- **Qué es.** Caplin distingue dos maneras de organizar un tema:
  - **apretado** (*tight-knit*): forma convencional (oración, período), tónica firme, cadencia en
    su tonalidad, simetría, unidad motívica, ninguna redundancia;
  - **laxo** (*loose*): grupos asimétricos, armonía que se aleja de la tónica, cadencias evitadas,
    secuencias, unidades que se repiten de más, a veces ninguna cadencia.

  La norma: el tema principal es lo más apretado de la obra; la transición, el desarrollo, el tema
  secundario y la coda son más laxos. **La obra respira entre lo apretado y lo laxo.** Lo apretado da
  identidad y orientación; lo laxo, movimiento y espacio.
- **Receta.**
  1. En el plan, da a cada sección un grado de laxitud de 1 (apretado) a 5 (muy laxo).
  2. La curva típica de una pieza de 2–5 minutos: A = 1–2 · TR = 3–4 · B = 2–3 (un B lírico) o 4
     (un B de episodio) · RT = 4 · A' = 1–2 (pero comprimido) · coda = 3 (laxa al empezar, apretada
     al final).
  3. Lo más apretado va al principio. Si el primer tema ya es laxo, el oyente no tiene norma contra
     la que oír las desviaciones.
  4. Lo más laxo va en el centro (el «medio» de la obra) y justo antes del regreso.
- **Ejemplo real.** Beethoven, Sonata op. 31 n.º 2 «Tempestad», I, según Caplin (2010):
  - cc. 1–21, comienzo ambiguo, ni introducción lenta ni tema principal claro;
  - cc. 21–41, transición, con SC en el c. 41;
  - cc. 42–63, 1.er tema secundario, que **empieza** con una espera sobre la dominante
    (cc. 42–54) y cadencia en los cc. 55–63;
  - cc. 63–88, 2.º tema secundario y cierre, con cadencias evitadas y la cadencia en el c. 75.

  Todo lo que viene tras el c. 21 es laxo, y el tema secundario lo es más que nada: empieza sin
  tónica.
- **Error que evita.** Dos defectos opuestos:
  - «todo igual de apretado»: 4 + 4 con cadencia plena en cada sección. Es nuestro defecto 11
    («forma cuadrada»);
  - «todo igual de laxo»: deambular sin norma. Es el «no se entiende» del oyente.
- **Cómo se mide.** Un índice de laxitud por sección, de 0 a 1, que combine:
  - longitud real frente a la norma de la plantilla (8 o 16);
  - nº de cadencias evitadas o rotas;
  - % de compases sin tónica;
  - nº de unidades de ≤ 1 compás;
  - asimetría de los grupos.

  Se compara con la curva del plan.

### T4. Las técnicas de aflojamiento (el oficio del tema secundario, del episodio y de la coda)

- **Qué es.** El catálogo de Caplin para aflojar un tema sin perder su forma. Va más allá de las
  expansiones de `esquemas-de-frase.md` §3:
  1. **Presentación extendida**: la idea básica se dice tres veces, la 3.ª en otro grado.
  2. **Continuación expandida**: la fragmentación dura más de lo esperado, con más eslabones y un
     modelo–secuencia completo.
  3. **ECP**: cada acorde de la cadencia ocupa uno o más compases (I6 | IV | V | I).
  4. **Cadencias fallidas**: evitada, rota o abandonada (con V invertido), y vuelta a empezar.
  5. **SC interna** + espera sobre la dominante: el tema se parte en dos, como un antecedente sin
     consecuente.
  6. **Comienzo fuera de la tónica**: el tema arranca en I6, en IV o sobre V.
  7. **Varios temas secundarios** encadenados, el último el más laxo.
  8. **Zona post-cadencial**: codettas y, a veces, un tema de cierre nuevo.
- **Receta.** Para un B lírico de 16–24 compases, elige **dos** técnicas, no más:
  - la combinación más natural: 3 (ECP) + 4 (cadencia evitada y repetida);
  - para un B inquieto: 6 (empezar sobre V) + 2 (continuación larga).

  Cada técnica, en el sitio que le toca: 1 al principio, 2 en el medio, y 3, 4 y 8 al final.
- **Ejemplo real.** Op. 31 n.º 2, I: el 1.er tema secundario empieza con la técnica 6, sobre la
  dominante (cc. 42–54). El 2.º usa la 4, con cadencias evitadas antes de la cadencia del c. 75, y
  luego la 8, la zona post-cadencial (cc. 75–88).
- **Error que evita.** B «igual de cuadrado que A» y, en el extremo opuesto, el B que se alarga con
  relleno (secuencias de más), sin un procedimiento reconocible.
- **Cómo se mide.** Las técnicas 1, 3, 4, 5 y 6 se detectan con el cifrado: la idea básica tres
  veces, un acorde por compás en la cadencia, V → no-I en el punto cadencial, una SC a mitad de la
  sección, el primer acorde distinto de I. Basta con contar cuántas hay por sección y compararlo con
  el plan.

### T5. Formas temáticas pequeñas: ternaria pequeña y binaria pequeña

- **Qué es.** Son las formas del *tema*, más grandes que la oración y el período, y son las que se
  usan como tema principal de un rondó o de una pieza de carácter:
  - **ternaria pequeña** (a–b–a'): una exposición (a: período u oración, que cadencia), un **medio
    contrastante** (b) y una recapitulación (a'). El medio contrastante casi siempre es laxo, gira
    hacia la dominante y acaba con una **espera sobre V** (Schoenberg: el medio suele «estar sobre
    la dominante»). En a' se ajusta la cadencia para que cierre en la tónica;
  - **binaria pequeña** (a–b): dos partes, a menudo repetidas, sin regreso del comienzo; la 1.ª
    puede acabar en V.
- **Receta (ternaria pequeña de 16–24 compases).**
  1. a = 8 compases, con cadencia en I o modulando a V.
  2. b = 4–8 compases: fragmentos de a (no material nuevo), armonía hacia V, y 2–4 compases
     sobre V al final.
  3. a' = 4–8 compases: la 1.ª frase de a y una cadencia nueva, más fuerte, en I. Se puede
     comprimir, con solo el consecuente.
  4. Si la obra entera es una ternaria grande (T36), este tema pequeño es su A.
- **Ejemplo real.** Beethoven, op. 79, III (corpus), el estribillo es una binaria pequeña con las
  repeticiones escritas:
  - 1.ª parte (cc. 1–8, repetida en cc. 9–16), que **modula a la dominante**: acaba en re (c. 8);
  - 2.ª parte (cc. 17–24, repetida en cc. 25–32): el motivo de bordadura va en octavas entre las dos manos
    (cc. 17–20) y vuelve a sol en el c. 24.

  Es un estribillo de rondó que empieza fuera de casa, en la 2.ª parte, y vuelve.
- **Error que evita.** Que el «tema» de una pieza sea un solo período de 8 compases y lo demás
  relleno. Una pieza de 3 minutos necesita un tema con forma interna: así el regreso tiene algo que
  comprimir.
- **Cómo se mide.** Se mira si hay una cadencia o una SC en el compás 8 (± 1) del tema y si su
  comienzo vuelve hacia el compás 13–17. La partitura en texto lo deja ver.

### T6. Tipos de tema románticos: lo que la oración clásica se volvió en el XIX

- **Qué es.** Lo que el romanticismo añade a los tipos de tema clásicos:
  - **la oración que se disuelve** (BaileyShea): idea, repetición y una **3.ª formulación** que no
    fragmenta, sino que se abre en una línea larga y desemboca en la cadencia o en otra sección;
  - **la oración AABA**: idea, repetición, contraste y regreso de la idea, en el espacio de una
    oración. Es la «forma lírica» de muchas canciones y *Lieder ohne Worte*;
  - **la cadena de oraciones** (Vande Moortele, Liszt): oraciones completas e incompletas, una tras
    otra, con impulso hacia delante. Es la manera romántica de **sonar a desarrollo**;
  - **el cierre impuesto desde arriba**: la cadencia llega porque la sección tiene que terminar, no
    porque la frase lo pida. En una música en la que todo es laxo, la función se aclara con la
    instrumentación, la dinámica o el tempo.

  Un dato medido: de 167 oraciones de los poemas sinfónicos de Liszt, solo el **10 %** tiene la
  proporción clásica presentación : continuación = 1 : 1. El grupo más numeroso tiene una continuación
  de **menos de la mitad** de la presentación. Y la repetición es secuencial en más del 50 % de los
  casos (Vande Moortele, 2011).
- **Receta.**
  - Para un tema romántico lírico: presentación de 4 + 4 compases (la idea y su repetición en
    secuencia, un grado más arriba), y una continuación **corta** (2–3 compases) que se disuelve en
    la cadencia. O bien una continuación **larga** (8 o más), que es la «línea larga» de
    `composicion-global.md` §4.
  - Para un desarrollo o un episodio agitado: una cadena de 3–4 oraciones incompletas, cada una más
    corta que la anterior.
- **Ejemplo real.**
  - Liszt, *Tasso*, final, cc. 397–418: un modelo de 8 compases cuya repetición en secuencia se corta
    a los 6, y una continuación que fragmenta en 2, 1 y ½ compás (Vande Moortele, 2011, ej. 8).
  - Liszt, *Ce qu'on entend sur la montagne*, cc. 309–378: una cadena de oraciones que forma todo el
    núcleo del desarrollo.
- **Error que evita.** Escribir oraciones clásicas de 4 + 4 en un estilo romántico: suena a
  «ejercicio». También la repetición literal de la idea básica, que es la norma clásica (42 % en
  Liszt) pero suena plana si no la cambia nada más.
- **Cómo se mide.** Se calcula la proporción continuación : presentación de cada tema y el tipo de
  repetición (literal, secuencial o pregunta–respuesta). Ambas cosas salen de las alturas y del
  cifrado.

---

## II. Cómo se crean el inicio, el medio y el final

### T7. Cómo empezar: los cuatro comienzos

- **Qué es.** Hay cuatro maneras de empezar, y cada una promete una obra distinta:
  1. **Directo en la tónica**: tónica firme, idea básica completa. Es el clásico; promete claridad.
  2. **Antes del comienzo**: 1–4 compases de acompañamiento solo, antes de la melodía (Rothstein lo
     llama prefijo). Es el romántico lírico; fija el «suelo» de la obra.
  3. **Fuera de la tónica**: empezar sobre V, sobre IV o en otra tonalidad, de modo que la tónica
     se *gane*. Promete un viaje: la primera cadencia en la tónica es ya un acontecimiento.
  4. ***In medias res***: empezar con algo que suena a medio o a final (una cadencia, un fragmento),
     como si la música ya estuviera sonando.
- **Receta.**
  - Elige el comienzo según el argumento de la obra: 1 para lo clásico y lo danzable; 2 para el
    nocturno, la romanza y la canción; 3 para el scherzo, la balada y todo lo que «busca»; 4, solo con
    una razón dramática.
  - Si eliges 3 o 4, la tónica en estado fundamental tiene que llegar, firme, antes del 15 % de la
    obra; si no, el oyente pierde el suelo.
  - En el 2, el prefijo ya contiene la célula rítmica del acompañamiento de toda la sección; no es
    una «introducción» aparte.
- **Ejemplo real.** Mendelssohn, op. 16 n.º 2 (corpus) es un comienzo de tipo 3:
  - cc. 1–4: una llamada de notas repetidas sobre si5, la dominante, sin bajo;
  - cc. 5–8: la figura del tema, aún sobre la dominante;
  - c. 9: llega por fin el bajo, que sube desde sol1 hacia la cadencia en mi menor de los cc. 12 y 16.

  La tónica se gana en 12 compases.
  Dvořák, op. 75 n.º 1 (corpus), es un tipo 1 casi puro: la tónica si♭ tenida en el bajo
  (c. 1) y la melodía que entra con el acompañamiento.
- **Error que evita.** El comienzo «neutro», que no elige: dos compases de acordes en la tónica que
  no son ni prefijo con identidad ni tema. Es nuestra «introducción de telón».
- **Cómo se mide.** Primer compás con bajo en la tónica en fundamental y en tiempo fuerte (en el
  tipo 3, cuánto tarda); compases de acompañamiento antes de la primera nota de la melodía (tipo 2).

### T8. Cómo crear un medio: el núcleo, el pre-núcleo y la armonía errante

- **Qué es.** El «medio» de una obra (desarrollo, episodio central, B agitado) tiene una forma
  propia, la de Caplin, que viene de Ratz:
  - **pre-núcleo** (opcional): una entrada tranquila, a menudo con el tema principal en otra
    tonalidad;
  - **núcleo**: un **modelo** de 4–8 compases, nuevo o sacado del tema; su **secuencia** (1–2
    veces); **fragmentación** del modelo; y una llegada a la dominante;
  - **espera sobre la dominante**: la RT, que se trata en T22.

  Schoenberg llama a la armonía de estos pasajes **armonía errante** (*roving harmony*): ninguna
  región se afianza. Para modular, se neutralizan las notas que distinguen una región de otra.
- **Receta (un medio de 12–24 compases).**
  1. Elige el modelo: 2–4 compases del tema principal o de la transición, con su bajo.
  2. Secuéncialo por 2.as ascendentes (sube la tensión) o por 5.as descendentes (avanza hacia una
     meta). Haz dos eslabones como máximo; el 3.º se rompe (`composicion-global.md` §4).
  3. Fragmenta: queda solo la cabeza del modelo, en unidades de 1 compás y luego de ½.
  4. Llega a la V de la tonalidad del regreso y quédate en ella (T22).
  5. El pico de tensión de la obra está aquí o al principio del regreso.
- **Ejemplo real.** Op. 13, III, episodio C (cc. 79–106) en la♭: un episodio contrapuntístico (Huguet
  habla de su contrapunto en décimas paralelas) que acaba con escalas que bajan y un bajo
  sol–fa–fa♯ (cc. 104–106) que desemboca en el pedal de sol del c. 107. Es un medio con
  pre-núcleo lírico y llegada cromática a la dominante.
- **Error que evita.** El B que es «otra canción» (un tema apretado nuevo, con su cadencia) en una
  obra que pide un medio dinámico; o la secuencia mecánica de 4 eslabones (defecto 13).
- **Cómo se mide.** Se busca modelo–secuencia: la misma figura de intervalos en el bajo y la
  melodía, transportada. Se mide el ritmo armónico y la longitud de las unidades, que debería
  menguar, en las tres fases. El analizador ya detecta la «escalera»; falta detectar el acortamiento.

### T9. Cómo terminar: la cadencia, la liquidación y el cierre romántico

- **Qué es.** Sensación de final en tres capas:
  1. **Armónica**: la cadencia. La CAP es la más fuerte y la SC la más abierta; la cadencia expandida
     (ECP) es la más solemne.
  2. **Motívica: la liquidación** (Schoenberg). Se eliminan poco a poco los rasgos característicos
     del motivo hasta que solo queda lo convencional: una escala, una nota repetida, un acorde. Lo
     convencional ya no pide continuación.
  3. **Post-cadencial**: codettas de 1–2 compases que repiten la llegada; prolongan la tónica y bajan
     la energía.

  En el XIX aparecen cierres sin la CAP clásica: plagales, cierres sobre un pedal de tónica, un
  cierre que se apaga (disipación) o la cadencia «abandonada» que se sustituye por una llegada de
  textura. Funcionan solo si la obra ya ha cerrado antes con una CAP en algún punto importante.
- **Receta (los últimos 8 compases de una sección o de la obra).**
  1. Compases 1–2: el motivo completo, por última vez.
  2. Compases 3–4: solo su ritmo, o solo su intervalo característico (liquidación).
  3. Compases 5–6: la cadencia (CAP), con el bajo 4–5–1 o 2–5–1.
  4. Compases 7–8: codetta: tónica, quizá un eco de la cabeza del motivo en otro registro.
- **Ejemplo real.**
  - Op. 13, III, cc. 194–197: la fórmula i–iv–V–i, repetida con *sf*, liquida el estribillo hasta la
    pura cadencia.
  - Dvořák, op. 75 n.º 1, cc. 73–80: la melodía desciende por la♭5 (c. 73) y sol♭5 (c. 75) hasta las
    notas largas de fa4 y si♭3 (cc. 77–79), y queda un solo acorde de tónica (c. 80). Es una
    liquidación hacia el registro grave.
- **Error que evita.** El final que se anuncia solo con *rit.* y un acorde largo, sin liquidar: el
  motivo sigue «vivo» y el final suena cortado. Y la coda que repite células en lugar de liquidarlas
  (defecto 15).
- **Cómo se mide.** Índice de liquidación en los últimos 8–12 compases. Se toman los rasgos del
  motivo (intervalos y ritmo de su cabeza) y se cuenta cuántos sobreviven en cada compás; la cuenta
  debe bajar de forma monótona.

### T10. Funciones cambiadas: el final que empieza y el comienzo que termina

- **Qué es.** Una unidad tiene la *forma* de una función y aparece en el *sitio* de otra. Ejemplos:
  - un tema que empieza con una cadencia;
  - una codetta que se pone a desarrollarse;
  - una obra que termina con su frase inicial.

  Es un recurso de humor (Haydn) o de profundidad (Beethoven, Schumann), y es la puerta al
  *becoming* (T27).
- **Receta.** Una vez por obra, como mucho dos:
  - termina con el gesto inicial (si la obra empezaba con un gesto de cierre, mejor aún);
  - o empieza una sección con una fórmula de cadencia, de modo que el oyente crea que algo se cierra
    cuando algo se abre.

  El cambio tiene que oírse, así que la norma de la obra debe estar clara antes.
- **Ejemplo real.** Haydn, Cuarteto op. 33 n.º 2 «La broma», IV: el estribillo, fragmentado con
  silencios, termina con su frase inicial: el «comienzo» hace de final, y el público no sabe cuándo
  aplaudir. Mozart, Sonata K. 545, I, empieza la reexposición en la subdominante (c. 42): la
  función «regreso» en el sitio tonal de un «medio».
- **Error que evita.** La previsibilidad total (cada función en su sitio y con su traje), que es una
  de las razones de que una obra correcta no sea memorable.
- **Cómo se mide.** No se mide bien: se declara en el plan (`[concepto]`) y lo juzga el crítico.

---

## III. Expansión y compresión

Lo que ya está en `esquemas-de-frase.md` §3 (extensión, expansión, compresión, elisión, cadencia
evitada, *one more time*) es la parte de Caplin. Aquí van Koch (la fuente del XVIII), Rothstein (la
teoría moderna) y la expansión en el nivel de la sección, que es la que nos falta.

### T11. La taxonomía de Koch: repetición, apéndice, paréntesis y telescopaje

- **Qué es.** H. C. Koch (*Versuch einer Anleitung zur Composition*, 1782–1793) enseñaba a componer
  partiendo de frases de 4 compases y **alargándolas** con procedimientos fijos. Es el método de
  taller del clasicismo:
  - **repetición** de toda la frase o de una parte (el compás cadencial, el penúltimo);
  - **apéndice** (*Anhang*): material tras la cadencia, que la confirma;
  - **paréntesis** o **inserción** (*Einschiebsel*): un compás o un grupo intercalado en medio, que
    se puede quitar sin romper la frase;
  - **telescopaje** (*Tacterstickung*): dos frases se solapan y se «ahoga» un compás. Es la
    compresión.
- **Receta (taller).**
  1. Escribe la frase básica de 4 compases.
  2. Escribe las variantes de 5, 6 y 7 compases con un único procedimiento cada una.
  3. Escoge la que mejor sirva a la función: la repetición del compás cadencial para retrasar el
     final, el paréntesis para un detalle expresivo y el apéndice para cerrar una sección.
  4. Comprueba que, al quitar lo añadido, queda la frase de 4 (es la «frase básica» de Rothstein):
     así la expansión se oye como tal, y no como desorden.
- **Ejemplo real.** Op. 13, III, estribillo. La 1.ª frase cierra en el c. 8 (8 compases); la 2.ª
  (cc. 9–17) tiene 9, porque repite la unidad de escala descendente desde si♭5 (cc. 12–13 =
  cc. 14–15, la 2.ª vez con la octava do5–do6 añadida) antes de la cadencia en *f* (cc. 16–17). Es una
  repetición de Koch, en el sitio justo: antes de la cadencia.
- **Error que evita.** La irregularidad arbitraria: una frase de 5 compases que no es «4 + 1»
  reconocible, sino un compás de más sin sentido.
- **Cómo se mide.** Se busca, en la frase, un compás o un grupo idéntico o secuencial al anterior
  (repetición), o material tras la CAP (apéndice). Comparar con la frase básica declarada en el plan
  (`frase = "4 → 5 (repite c. 4)"`).

### T12. Rothstein: frase básica y expandida, prefijo, sufijo, solapamiento y enlace

- **Qué es.** Rothstein (*Phrase Rhythm in Tonal Music*, 1989) separa la **frase** (un movimiento
  tonal con dirección) del **hipermetro** (la agrupación de compases en fuertes y débiles).
  - Una **frase expandida** se entiende como una frase básica más corta a la que se ha añadido
    material. La expansión no se reparte por igual: se concentra en un punto.
  - Las pistas de una expansión son tres: el ritmo armónico se frena, hay una conexión evidente por
    encima del hueco (un «paréntesis»), o el hipermetro se rompe.
  - Hay expansiones **externas**: el **prefijo**, antes del comienzo, y el **sufijo**, tras la
    cadencia. Y hay expansiones **internas**: repetición, estiramiento e interpolación.
  - El **solapamiento** (*overlap*) es que el final de una frase y el comienzo de la siguiente
    coincidan. A veces deja intacto el hipermetro y a veces lo cambia: el compás 4 de un grupo pasa a
    ser el 1 del siguiente. Este cambio es la **reinterpretación métrica**.
  - El **enlace** (*lead-in*) es una figura melódica que cruza la frontera entre frases, sin
    solaparlas, y que lleva de una a otra manteniendo el hipermetro.
- **Receta.**
  1. Decide el hipermetro de cada sección: grupos de 4 compases, por defecto.
  2. Para unir dos frases **sin cambiar el hipermetro**, usa un enlace: la melodía o una voz interior
     rellena el compás de la cadencia con una anacrusa larga hacia la frase siguiente.
  3. Para **acelerar** (en la transición o en la stretta), usa el solapamiento con reinterpretación:
     el compás de la cadencia es el 1 de la frase siguiente, y la sección se comprime.
  4. Para **dar aire** (en una sección lírica), usa un sufijo de 1–2 compases (eco de la cadencia).
  5. Para un final de sección de peso, usa la ECP como expansión interna (cada acorde, un compás).
- **Ejemplo real.**
  - Op. 13, III, c. 182: el último compás del estribillo es a la vez el primero de la coda (los
    tresillos empiezan en la 2.ª mitad del compás de la cadencia). Es un solapamiento.
  - Op. 13, III, c. 61: la anacrusa del estribillo (sol4–do5–re5) sale del acorde de V7 tenido. Es un
    enlace que cruza de la RT al estribillo sin romper el hipermetro.
- **Error que evita.** Las frases separadas por un compás de silencio o de nota tenida, todas iguales
  (nuestro «4 + 4 con cesura»), y el solapamiento puesto al azar, que hace tropezar al oyente.
- **Cómo se mide.**
  - Hipermetro inferido: los compases de llegada cadencial y los cambios de textura marcan los
    compases fuertes.
  - Una reinterpretación es un grupo de 3 o de 5 entre dos fuertes.
  - Un enlace es una figura en el compás de la cadencia que lleva a la nota inicial de la frase
    siguiente.

### T13. Desvío temporal y desvío permanente

- **Qué es.** Dos formas de alargar una frase a partir de un punto en que **otra continuación era
  posible**:
  - **desvío temporal** (*detour*): la frase se va y vuelve al camino;
  - **desvío permanente** (*reroute*): la frase se va y llega a la cadencia por otro camino.

  Son las expansiones que suenan más «compuestas», porque cambian el contenido, no solo lo
  alargan.
- **Receta.** En el consecuente de un período: los 2 primeros compases como en el antecedente; en
  el 3.º, en lugar del giro esperado, un acorde inesperado (♭VI, una dominante secundaria hacia ii);
  1–2 compases por ese camino; y la cadencia desde allí. El consecuente pasa de 4 a 6 compases.
- **Ejemplo real.**
  - Maria Theresia von Paradis, «Sicilienne», cc. 1–10: antecedente de 4 y consecuente de 6, con un
    desvío permanente.
  - Mendelssohn, *Las Hébridas*, cc. 9–26: un desvío temporal.

  Los dos ejemplos son de Open Music Theory, «Expansion and Contraction».
- **Error que evita.** El consecuente que es copia del antecedente con otra cadencia: es nuestro
  período «de manual».
- **Cómo se mide.** Antecedente y consecuente deben coincidir en los compases 1–2 y divergir en
  armonía a partir del 3; luego se mide la longitud.

### T14. La expansión en el nivel de la sección

- **Qué es.** Las técnicas de T11 y T12 se aplican también a las secciones: una RT, una transición o
  una coda pueden ser la versión expandida de otra anterior. Así el oyente reconoce el gesto y,
  además, siente que esta vez «pesa más».
- **Receta.**
  1. Escribe primero la versión corta (la primera RT, por ejemplo, de 4 compases).
  2. Para la segunda, añade un **prefijo**: 6–10 compases antes de los 4, sobre el mismo pedal, que
     suban por registro.
  3. Mantén el final idéntico (los mismos 4 compases), para que el oyente reconozca la «puerta».
- **Ejemplo real (comprobado en el corpus).** Op. 13, III:
  - la 1.ª RT (cc. 58–61) tiene 4 compases sobre el pedal de sol: una escala que baja desde fa6
    (cc. 58–59) y el V7 tenido (cc. 60–61);
  - la 2.ª RT (cc. 107–120) tiene 14: arpegios sobre el sol grave que suben por registros (cc. 107–112,
    *ff* en el c. 111), tresillos (cc. 113–116) y, en los cc. 117–120, **los mismos cuatro compases**
    de la 1.ª RT (fa6 en el c. 117, V7 tenido en los cc. 119–120).

  La RT larga contiene a la corta.
  Y llega después del episodio más lejano (la♭), que pide una preparación más larga.
- **Error que evita.** Las RT de 2 compases, iguales en todos los regresos (defecto 26), y las RT
  distintas cada vez, que no crean «puerta».
- **Cómo se mide.** Se comparan los últimos *n* compases de cada RT (deberían coincidir) y su
  longitud total (la RT que sigue a la sección más lejana debería ser la más larga).

### T15. La compresión de los regresos

- **Qué es.** Cada regreso de A es más corto que el anterior. El oyente ya conoce el tema, y la
  repetición completa le sobra. Comprimir es quitar una repetición, quedarse con el consecuente o
  terminar en la cadencia de la 1.ª frase.
- **Receta.**
  - 1.er regreso: 75–100 % del A original.
  - 2.º regreso (si lo hay): 50–75 %.
  - Último regreso: 25–60 %, porque la coda completa el trabajo.
  - Lo que se quita es la repetición o la presentación; lo que se queda es la **cadencia fuerte**.
- **Ejemplo real (corpus).**
  - Op. 13, III: los estribillos duran 17, 17, 14 y 12 compases.
  - Dvořák, op. 75 n.º 1: A dura 32 compases (cc. 1–32: período de 16, repetido con otro
    acompañamiento), y los dos regresos, 8 cada uno (cc. 45–52 y 65–72). Solo vuelve el consecuente
    (c. 45 = c. 9, re5–sol5–fa5), es decir, la cuarta parte.
- **Error que evita.** El regreso literal y completo (defecto 12, «un regreso calca otro») y la obra
  que se alarga sin necesidad.
- **Cómo se mide.** Longitud de cada regreso / longitud de A. Aviso si un regreso no final es
  > 100 % o si el último es > 75 % sin una razón declarada.

---

## IV. Ritmo de frase e hipermetro

### T16. Hipermetro planificado y reinterpretación métrica

- **Qué es.** El hipermetro es el compás de compases (`composicion-global.md` §4). Lo nuevo aquí es
  **planificarlo** como una capa más:
  - **comienzo acentuado**: el compás 1 de cada grupo es el fuerte (lo normal en el clasicismo);
  - **final acentuado**: el compás de llegada cadencial es el fuerte. Es frecuente en el
    romanticismo y en los finales de sección;
  - **reinterpretación**: el compás 4 de un grupo se convierte en el 1 del siguiente (con un
    solapamiento, T12), y aparece un grupo de 3. Es una aceleración.
- **Receta.**
  1. En el plan, escribe el hipermetro de cada sección: `"4 4 4 (4=1) 3 4"`.
  2. Pon el hipermetro más regular en A, una reinterpretación en la transición o la RT, y un final
     acentuado en la coda (la cadencia final, en compás fuerte).
  3. Haz que el acompañamiento confirme el hipermetro: cambio de bajo o de figura en los compases
     fuertes.
  4. Si una frase tiene 5 compases, decide si es 4 + 1 (sufijo) o 1 + 4 (prefijo), y que el
     acompañamiento lo diga.
- **Ejemplo real.** Beethoven, op. 2 n.º 2: un solapamiento que en la práctica quita un compás del
  hipermetro, según la guía de estudio de Rothstein citada en Open Music Theory. En op. 13, III,
  c. 182, el solapamiento con la coda hace que la coda arranque en el compás de la cadencia.
- **Error que evita.** Hipermetro accidental: frases de 4 compases con el acento del acompañamiento
  en el 2.º, o grupos de 3 sin intención, que el oyente nota como «tropiezos». Y el hipermetro
  rígido de principio a fin.
- **Cómo se mide.** Se infiere un hipermetro por sección (cambios de bajo, entradas de frase,
  llegadas cadenciales, dinámica) y se compara con el declarado en el plan. Se cuentan las
  reinterpretaciones.

### T17. Disonancia métrica como eje de tensión (Krebs)

- **Qué es.** Krebs (*Fantasy Pieces*, 1999, sobre Schumann) trata el metro como capas de pulsos que
  pueden estar alineadas (consonancia) o en conflicto (disonancia):
  - **disonancia de agrupación** (G 3/2): una capa de 3 contra una de 2. Es la hemiolia;
  - **disonancia de desplazamiento** (D 3+1): dos capas del mismo tamaño, desplazadas (acentos en la
    parte débil, síncopas sostenidas).

  Una obra traza una **progresión métrica**: consonancia, entrada de la disonancia, intensificación y
  resolución (o no). Es un eje de tensión independiente de la armonía.
- **Receta.**
  1. En A: consonancia; a lo sumo, una hemiolia en la cadencia (en 3/4, típica antes de la CAP).
  2. En la transición o B: un desplazamiento sostenido (el acompañamiento a contratiempo, o la
     melodía desplazada medio compás) durante 4–8 compases.
  3. En el clímax: las dos disonancias juntas.
  4. En la coda: la resolución, con la capa desplazada que «cae» en su sitio. O bien, si la obra es
     inquieta, la disonancia sin resolver, de forma deliberada.
- **Ejemplo real.**
  - Schumann, *Carnaval*, op. 9, «Préambule», cc. 25–32: un desplazamiento D 3+1 en el 3.er compás,
    y luego una agrupación G 3/2.
  - Schumann, *Grillen*, op. 12, cc. 17–24: una anacrusa recurrente que desplaza toda la capa.

  Ambos, según la reseña de Samarotto (MTO, 2000).
- **Error que evita.** El pulso de «organillo»: todo en consonancia métrica durante 3 minutos.
  Nuestros temas no tienen ni una síncopa estructural.
- **Cómo se mide.** Se detectan, en el fichero de eventos, los acentos (duración larga, *sf*, entrada
  del bajo) fuera de los tiempos fuertes del compás escrito, en rachas de ≥ 2 compases
  (desplazamiento), y los grupos de 3 tiempos en compases de 2 o de 4 (agrupación). La curva por
  sección se compara con el plan.

### T18. El ritmo armónico como pulso de la forma

- **Qué es.** Más allá de la regla de `armonia.md` §2: el ritmo armónico **dibuja** la función.
  - En el inicio, es lento (un acorde por compás o menos).
  - En la continuación, se acelera (dos por compás).
  - Justo antes de la cadencia, lo más rápido; luego se frena en la cadencia expandida.
  - En el pedal de la RT, es casi nulo arriba y nulo abajo.

  La aceleración del ritmo armónico es una de las señales de «medio» más fiables (T2).
- **Receta.** En el plan, para cada frase, el perfil del ritmo armónico: `1-1-2-2-4-1` (acordes por
  compás). El perfil normal de una oración es lento → rápido → cadencia. Para un final de sección
  solemne, el perfil es el de la ECP: rápido → lento.
- **Ejemplo real.** Op. 13, III: el estribillo cambia de acorde cada medio compás (cc. 1–7, i–V
  alternos), y la RT de los cc. 107–120 mantiene el V durante 14 compases: es el contraste máximo, y
  por eso el regreso «cae» con tanta fuerza.
- **Error que evita.** El bajo «en rejilla» (defecto 5): el mismo ritmo armónico en todas las
  secciones, que borra las funciones.
- **Cómo se mide.** Cambios de acorde por compás, del cifrado del plan o de las notas del bajo, en
  ventana de 4 compases; la curva se compara con las funciones declaradas.

---

## V. Evitar la cuadratura sin perder la claridad

### T19. Irregularidad clara: dónde, cuánto y cómo

- **Qué es.** Los maestros no evitan la cuadratura por todas partes: la **administran**.
  - La claridad viene de los **comienzos** (una idea básica reconocible, la tónica) y de las
    **cadencias** (fuertes, en su sitio).
  - La irregularidad vive en los **medios** y en los **finales**: continuaciones alargadas,
    cadencias retrasadas, solapamientos.
  - Wagner llamó «cuadratura» (*Quadratur der Tonsatzkonstruktion*) a la tiranía de la frase de 4
    compases; los románticos la disimularon sin abolirla, con solapamientos y enlaces.
- **Principios de taller.**
  1. **Regular al principio, irregular después.** El tema principal empieza con 2 + 2 o 4 + 4
     limpios; la irregularidad llega en la 2.ª mitad del tema o en su repetición.
  2. **Irregular en la longitud, regular en el pulso.** La frase puede tener 5, 6 o 7 compases, pero
     los compases fuertes del hipermetro siguen siendo perceptibles: la irregularidad está en
     *cuántos* grupos hay, no en que no haya grupos.
  3. **Una irregularidad audible por tema, no tres.**
  4. **Cada irregularidad, explicable como una frase básica + un procedimiento** (Koch, T11). Si no se
     puede explicar así, suena a error.
  5. **La irregularidad sirve a la función**: retrasar un final (extensión cadencial), acelerar un
     medio (solapamiento), dar aire a una llegada (sufijo), preparar un regreso (prefijo de la RT).
- **El catálogo (de menor a mayor efecto):**
  1. Enlace (*lead-in*) sobre la cesura: la frase sigue siendo de 4, pero no se oye la junta.
  2. El acompañamiento entra antes que la melodía (prefijo de 1 compás): 1 + 4.
  3. Eco de la cadencia (sufijo de 1–2 compases): 4 + 1.
  4. Repetición del compás precadencial (Koch): 4 → 5.
  5. Cadencia evitada y *one more time*: 4 → 6.
  6. Desvío permanente en el consecuente (T13): 4 + 6.
  7. Solapamiento con reinterpretación: 4 + 4 → 7.
  8. Continuación disuelta (T6): 4 + 4 + una línea de 6–10.
  9. Hemiolia o desplazamiento en la cadencia (T17).
  10. Tema compuesto asimétrico: 8 + 10.
- **Ejemplo real.**
  - Dvořák, op. 75 n.º 1, es **cuadrado** en A: período de 16, repetido. La claridad es total, y la
    irregularidad está en la **forma**: regresos de 8 y una coda que se apaga.
  - Op. 13, III, estribillo: 8 + 9 (repetición de Koch).
  - Mendelssohn, op. 16 n.º 2: 4 + 4 sobre la dominante y 4 + 4 en la tónica, pero la tónica no
    llega hasta el c. 9 (comienzo fuera de la tónica, T7).

  Los tres maestros son cuadrados *en algún nivel* y libres en otro.
- **Error que evita.** Nuestros dos extremos: la forma cuadrada (defecto 11) y, al corregirla, la
  irregularidad sin explicación (una frase de 5 que no es 4 + 1).
- **Cómo se mide.** Por tema:
  - nº de irregularidades (frases ≠ 4 u 8);
  - para cada una, el procedimiento declarado en el plan;
  - el hipermetro inferido (T16), que debería seguir teniendo compases fuertes claros.

  Avisos con dos umbrales:
  - 0 irregularidades en 16–24 compases (ya en `forma.md` §7);
  - más de 2 por tema.

---

## VI. Transiciones, retransiciones y modulación

### T20. Tipos de transición y cómo empiezan

- **Qué es.** Caplin clasifica las transiciones:
  - **modulante**: acaba en la SC de la nueva tonalidad, o sobre su V;
  - **no modulante**: acaba en la SC de la tonalidad de partida, y ese V se reinterpreta como I de la
    nueva;
  - **en dos partes**: una 1.ª parte no modulante con su SC y una 2.ª que modula.

  Y por cómo empieza:
  - con una **idea nueva**;
  - con una **reformulación del tema principal que se disuelve**: el tema empieza otra vez, pero en
    el 3.er o 4.º compás se desvía hacia la modulación. Esta es la más orgánica.
- **Receta (transición de 6–12 compases).**
  1. Empieza con la cabeza del tema principal (2 compases), *f* o con otra textura.
  2. Desvíala en el 3.er compás: dominante secundaria hacia la nueva región.
  3. Fragmenta y sube la energía: ritmo de superficie más rápido, *crescendo* y registro que sube.
  4. Llega a la SC, en la nueva tonalidad o en la de partida.
  5. Quédate 1–4 compases sobre V (*dominant lock*) y corta (T21).
- **Ejemplo real.**
  - Op. 13, III, cc. 18–24 (corpus): la transición empieza con un acorde de séptima en *fp* sobre
    si♭ (c. 18). Su modelo (V4/2 → i6 de fa menor, cc. 18–19) se repite un tono más abajo, hacia
    mi♭ (cc. 22–23). Acaba con una escala que baja de la♭5 sobre el V7 de mi♭ (c. 24) y se abre al
    tema B del c. 25. Es una transición modulante con idea nueva, construida como modelo–secuencia.
  - Mendelssohn, op. 16 n.º 2, cc. 17–24 (corpus): la llamada de notas repetidas del c. 1 vuelve en
    mi y luego en mi–fa♯ (cc. 17–20) y abre el giro hacia si (cc. 21–24). Es una transición que
    nace de la cabeza del tema.
- **Error que evita.** La transición «pegamento»: dos compases de acordes que modulan sin energía ni
  material propio. Y la transición que llega a la nueva tonalidad con una CAP (no hay «puerta»: la
  sección nueva empieza ya cerrada).
- **Cómo se mide.**
  - Tipo de la última cadencia de la transición (debe ser una SC o un V prolongado, no una CAP).
  - % de material del tema principal en sus 2 primeros compases.
  - Tendencia de la energía: densidad de ataques, registro y dinámica, que deben subir.

### T21. Ganancia de energía, cerrojo de dominante y cesura media (Hepokoski y Darcy)

- **Qué es.** En la teoría de la sonata, la transición (TR) es un **aumento de energía** que desemboca
  en la **cesura media** (MC). La MC es un hueco: un silencio, o un relleno ligero (*caesura-fill*,
  una sola voz que une). Anuncia que llega el tema secundario. Sus formas:
  - **SC de la nueva tonalidad** (V:SC MC), la más común;
  - **SC de la tonalidad de partida** (I:SC MC);
  - rara vez, una **CAP de la tonalidad de partida** (I:CAP MC).

  Los rasgos típicos:
  - energía que sube hasta la SC;
  - un **cerrojo de dominante** (V prolongado);
  - golpes de martillo (el acorde de V tres veces);
  - un bajo fa–fa♯–sol (o la♭–sol en menor);
  - el silencio.

  Si tras la MC no llega un S satisfactorio, la MC está **rechazada** (*declined*). Y si no hay MC,
  la exposición es **continua** (*Fortspinnung* hasta el EEC).
- **Receta (para el paso de A a B en una pieza breve, aunque no sea sonata).**
  1. Los 2–4 últimos compases de la transición, sobre V de la nueva región.
  2. El bajo llega a V por semitono (♯4–5 o ♭6–5).
  3. Golpes de V (2–3 acordes, en *f* o en *sf*) o una nota larga.
  4. La cesura: medio compás o un compás de silencio, o una sola voz (el piano solo, una figura que
     baja) como relleno.
  5. B empieza *p*, en otra textura.

  Usa la MC en **una** articulación de la obra (A → B); en las otras, une sin cesura (enlace, T12)
  para que no todas las juntas sean iguales.
- **Ejemplo real.** Mozart, Sonata K. 284, I: la transición llega a la SC y prolonga la dominante; la
  MC llega cinco compases después, con tres golpes de martillo en la mano izquierda y un tiempo de
  silencio (Open Music Theory).
- **Error que evita.** Las secciones que empiezan «a ciegas» y, al revés, la cesura igual en todas
  las juntas, que trocea la obra en bloques.
- **Cómo se mide.**
  - Se detecta la MC: un silencio general o una sola voz de ≥ ½ compás, precedido de V.
  - Se comprueba que haya, como mucho, 1–2 cesuras generales en la obra.
  - Se comprueba que tras cada cesura cambie la textura.

### T22. La retransición: preparar el regreso

- **Qué es.** La RT es la «espera sobre la dominante» que **pide** el regreso de A. Sus herramientas:
  - **pedal de dominante** de la tónica principal (4–16 compases);
  - **anticipaciones** de la cabeza del tema: falsas entradas, fragmentos del motivo sobre el pedal;
  - **liquidación**: el material de la sección que se va se reduce a ritmo, luego a una nota;
  - **curva de registro**: subida hacia un pico y caída, o bajada hasta el grave;
  - **suspensión**: un V7 tenido o una fermata, y el regreso entra con su anacrusa;
  - en la música para solista, la ***Eingang***: un pequeño pasaje libre del solista sobre la V,
    que lleva al estribillo.
- **Receta (RT de 4–14 compases).**
  1. Llega al V de la tónica principal por el camino más tenso: ♭6–5 en el bajo (sexta aumentada) o
     un bajo cromático.
  2. Fija el pedal de V. Encima:
     - si la sección anterior era lírica, sube el registro y la dinámica;
     - si era agitada, bájalos.
  3. A mitad de la RT, deja aparecer la cabeza del tema principal, una o dos veces, incompleta y en
     otro registro.
  4. Los últimos 1–2 compases: el V7 solo, tenido o con una figura que liquida.
  5. El regreso entra sin cesura (con un enlace) o tras un silencio breve: elige uno de los dos y no
     repitas la elección en todos los regresos.
  6. La RT que sigue a la sección más lejana es la más larga (T14).
- **Ejemplo real (corpus).**
  - Op. 13, III, 1.ª RT (cc. 57–61): el bajo llega a sol desde la♭2 (c. 57, ♭6 bajo un acorde
    disminuido), y luego vienen un pedal de sol con la escala de fa6 (cc. 58–59), el V7 tenido en *sf* (c. 60)
    y la anacrusa del estribillo en *p* (c. 61).
  - Op. 13, III, 2.ª RT (cc. 104–120): un bajo sol–fa–fa♯–sol (cc. 104–107) y luego
    14 compases sobre sol, que se elevan hasta el *ff* del c. 111 antes de volver a la «puerta» de la
    1.ª RT.
  - Dvořák, op. 75 n.º 1, cc. 41–44: un bajo centrado en fa (V), adornado con mi♭ y sol♭, con la
    bordadura sol♭ (♭6) también en la melodía, y la vuelta del tema en el c. 45.
- **Error que evita.** El regreso «que llega sin avisar» (defecto 26: «algún cambio que no entendí»)
  y la RT sin anticipación, que hace del regreso un simple corte.
- **Cómo se mide.**
  - Compases sobre V de la tónica principal justo antes de cada regreso: un mínimo de 2 y, tras la
    sección más lejana, ≥ 4.
  - Aparición de la cabeza del tema (sus 3–4 primeros intervalos) en la RT.
  - Bajo de llegada: ♭6–5 o ♯4–5.

### T23. Modulación por regiones y neutralización (Schoenberg)

- **Qué es.** En *Structural Functions of Harmony*, Schoenberg defiende la **monotonalidad**: una
  obra tiene una sola tonalidad, y las demás son **regiones** de ella. Las ordena en un mapa
  (la «tabla de regiones») por su distancia a la tónica:
  - **cercanas**: la dominante, la subdominante, las relativas y la tónica menor;
  - **indirectas**: las mediantes y submediantes, mayores y menores;
  - **lejanas**: la napolitana, el tritono y las mediantes de las mediantes.

  Para pasar de una región a otra, se **neutralizan** las notas que las distinguen: se evitan o se
  reinterpretan, y la modulación se apoya en al menos un acorde común.

  Además, una región puede estar **establecida** (con su cadencia) o ser **de paso**: una
  tonicización sin cadencia. En el medio, la armonía errante (T8) no establece ninguna.
- **Receta (el mapa tonal de la obra).**
  1. Elige 2–3 regiones para la obra, no más.
     - B, en una región cercana o indirecta.
     - El medio, en una región indirecta o lejana, pero *de paso*: sin CAP, o con una sola.
     - La coda puede rozar una región lejana: ♭VI o la napolitana, como última pregunta (T30).
  2. La distancia de la región se corresponde con la intensidad dramática: cuanto más lejos, más
     larga la RT.
  3. Para cada modulación, anota el acorde común o la nota pivote.
  4. Antes de volver a la tónica, **neutraliza** las alteraciones de la región: por ejemplo, el
     sol♭ de una región bemol debe desaparecer o reinterpretarse como fa♯ (enarmonía) antes de
     afirmar la tónica.
- **Ejemplo real.**
  - Op. 13, III, en do menor: regiones mi♭ (relativa, cercana) en el episodio B y la♭ (♭VI,
    indirecta) en el episodio C. El B vuelve en do **mayor**, la tónica mayor (cc. 135–170). En la
    coda, una napolitana (re♭, c. 198, *ff*) y el estribillo en la♭ (cc. 203–206).
  - Dvořák, op. 75 n.º 1, en si♭: el episodio B se abre al lado bemol (la♭5 en el c. 33, sol♭5 en el
    c. 41). En B' (cc. 53–64), la misma melodía va sobre otro bajo: re–la♭ en el c. 54, donde B tenía
    do (c. 34), y sol♭ (fa♯ enarmónico) en el c. 55, donde B tenía re (c. 35).
- **Error que evita.** Modular a la región «de siempre» (V o relativa) sin pensar en la distancia, y
  amontonar regiones (defecto 14, «catálogo» de colores).
- **Cómo se mide.** Se calcula la distancia de cada región a la tónica en la tabla (pasos en el
  círculo de 5.as + cambio de modo), por sección. Se cuentan las regiones establecidas (con CAP) y
  las de paso. Aviso si hay > 3 establecidas en < 5 minutos, o si la más lejana no va seguida de la
  RT más larga.

---

## VII. Teoría de la sonata aplicada a piezas breves

### T24. Rotaciones y el principio de sonata

- **Qué es.** Hepokoski y Darcy leen la forma como **rotaciones**. La exposición fija un orden
  referencial (P – TR – S – C); el desarrollo y la reexposición lo **recorren de nuevo**, en orden,
  con alteraciones. De ahí sus tipos:
  - **tipo 1**: sin desarrollo;
  - **tipo 2**: forma binaria de sonata: la 2.ª rotación empieza con P en otra tonalidad, se
    desarrolla y recapitula solo desde TR o S en la tónica;
  - **tipo 3**: la de manual;
  - **tipo 4**: rondó-sonata;
  - **tipo 5**: concierto.

  Junto a esto está el viejo **principio de sonata** (Cone, Rosen): lo que se expuso fuera de la
  tónica tiene que volver *en* la tónica antes del final.
- **Receta para una pieza de 2–5 minutos, aunque sea ternaria o rondó.**
  1. Piensa la obra como 2–3 rotaciones de un mismo orden de ideas, no como secciones sueltas.
  2. En cada rotación, cambia algo fijo: la tonalidad, el orden interno, la textura o la longitud.
  3. Aplica el principio de sonata a B: si B se expuso en otra región, haz que vuelva (aunque sea un
     fragmento) en la tónica, en la coda o en el último regreso.
  4. Para una pieza breve con dramatismo, el tipo 2 es ideal: 1.ª rotación (P en I, S en V);
     2.ª rotación (P en otra región, se desarrolla y desemboca en S en I); coda.
- **Ejemplo real.** Op. 13, III, es un rondó-sonata (tipo 4): el episodio B, expuesto en mi♭
  (cc. 25–57), vuelve en do mayor (cc. 135–170), es decir, en la tónica, tras el episodio central en
  la♭. Es el principio de sonata dentro de un rondó.
- **Error que evita.** El B que no vuelve nunca y deja la obra sin resolver, o que vuelve igual y en
  su región original: no hay «reconciliación».
- **Cómo se mide.** Se busca, tras el centro de la obra, una aparición del material de B (sus
  intervalos y ritmo) con bajo en la tónica. Aviso si B se expuso fuera de la tónica y no vuelve en
  ella.

### T25. Puntos de llegada: el EEC, el ESC y su fracaso como argumento

- **Qué es.**
  - El **EEC** es la primera CAP satisfactoria de la tonalidad secundaria que sigue con material
    distinto: es la meta de la exposición.
  - El **ESC** es su equivalente en la reexposición, en la tónica: la meta de la obra.

  La forma, vista así, es una **trama**: el oyente espera esas llegadas, y el compositor las da, las
  retrasa o las niega. Una **deformación** (Hepokoski y Darcy) es una desviación marcada de la
  norma: un ESC que no llega, un S que no cadencia, una MC bloqueada. La deformación es la que lleva
  el **sentido**: el ESC que fracasa en la reexposición y se consigue solo en la coda, por ejemplo,
  es una obra que «lucha».
- **Receta.**
  1. En el plan, marca los dos puntos de llegada de la obra: la meta de la exposición (la primera
     CAP en la región de B) y la meta de la obra (la CAP en la tónica tras el regreso).
  2. Decide qué pasa con cada uno: llega, se retrasa (con *one more time*) o fracasa (cadencia rota
     o abandonada).
  3. Si fracasa en el regreso, la coda tiene que conseguirlo. Así la coda tiene una función.
  4. Solo una deformación por obra, y declarada en `[concepto]`.
- **Ejemplo real.** Op. 31 n.º 2, I: la cadencia del 2.º tema secundario se evita varias veces y solo
  se reconoce en retrospectiva en el c. 75 (Caplin, 2010; Schmalfeldt la sitúa en el c. 87). La
  llegada es un proceso, no un punto.
- **Error que evita.** Las cadencias «de trámite», todas iguales y sin peso: el oyente no sabe cuál
  es *la* llegada. Nuestro defecto de «CAP cada pocos compases» es la falta de jerarquía de llegadas.
- **Cómo se mide.**
  - Se marca la CAP más fuerte de cada mitad de la obra: duración, registro, dinámica y bajo 5–1 en
    fundamental.
  - Se comprueba que coincida con la meta declarada.
  - Aviso si hay ≥ 3 CAP igual de fuertes en la tónica antes de la coda.

### T26. Génesis teleológica: el tema que se va formando

- **Qué es.** Hepokoski, a propósito de Sibelius: en cada rotación, un gesto pequeño plantado al
  principio **crece**, hasta que en la última aparece como tema completo, el ***telos***. La obra
  entera es el proceso de nacer ese tema. Es la versión a gran escala del *becoming* (T27).
- **Receta.**
  1. Compón primero el *telos*: el tema completo que sonará en la última rotación o en la coda.
  2. Sácale un fragmento de 2–4 notas (su cabeza o su intervalo característico) y plántalo en la
     1.ª sección, como contracanto o en el bajo, sin destacarlo.
  3. En la 2.ª sección, dale 1–2 compases, aún sin cadencia.
  4. En la 3.ª, una frase casi completa que se interrumpe.
  5. En la coda (o en el último regreso), el tema completo, en el registro y la dinámica
     reservados.
- **Ejemplo real.** Sibelius, Sinfonía n.º 5, final: el «tema de los cisnes» va cobrando forma hasta
  su apoteosis final (Hepokoski, *Sibelius: Symphony No. 5*, 1993). Ya lo recoge nuestra ficha de ADN
  de Sibelius.
- **Error que evita.** La coda sin contenido y el clímax que no tiene «por qué». La génesis
  teleológica da al final una razón de ser.
- **Cómo se mide.** Similitud melódica (intervalos y ritmo) de cada sección con el *telos*, que debe
  crecer de forma monótona. La herramienta de similitud de `no_copia.py` o de `perfil_estilo.py` se
  puede aplicar de la obra a sí misma.

---

## VIII. El *becoming* y la transformación

### T27. El *becoming* (Schmalfeldt): una función que se convierte en otra

- **Qué es.** Schmalfeldt (*In the Process of Becoming*, 2011), siguiendo a Dahlhaus y a la tradición
  «beethoveniano-hegeliana», describe la forma romántica como un **proceso**. Una unidad empieza con
  una función y, por el camino, se descubre que tiene otra. El oyente lo entiende **en retrospectiva**
  (Caplin lo llama reinterpretación retrospectiva). Ella lo escribe con una flecha doble:
  «introducción ⇒ tema principal».

  Los tipos que más sirven al compositor:
  1. **Introducción ⇒ tema**: lo que parecía un preámbulo resulta ser el tema.
  2. **Tema ⇒ transición**: el tema empieza a repetirse y, sin cesura, se convierte en transición (es
     la «reformulación que se disuelve» de T20).
  3. **Espera sobre la dominante ⇒ presentación**: un V prolongado que parecía final de transición
     resulta ser el comienzo del tema nuevo.
  4. **Codetta ⇒ tema**: un eco post-cadencial empieza a crecer y se vuelve un tema.
  5. **Tema ⇒ coda**: el último regreso no cierra y desemboca en la coda.
  6. **Acompañamiento ⇒ melodía**: la figura de acompañamiento de A se vuelve la melodía de B.
- **Ejemplo real.** Beethoven, op. 31 n.º 2, I.
  - Para Schmalfeldt hay tres *becomings*: introducción ⇒ tema principal (cc. 1–21); tema principal
    ⇒ transición (cc. 21–41); codettas ⇒ presentación del 2.º tema secundario (cc. 63–68).
  - Caplin (2010) los discute, pero propone otros dos: la espera sobre la dominante de la transición
    ⇒ presentación del 1.er tema secundario (cc. 42–49); y las cadencias evitadas del 2.º tema
    secundario ⇒ sección de cierre.

  Lo importante para el compositor es que **los dos autores oyen procesos así en la misma obra**.
  Otros ejemplos que estudia Schmalfeldt: Mendelssohn, Octeto op. 20; Schubert, D. 845 y D. 929.
- **Receta (un *becoming* en una pieza de 3 minutos).**
  1. Elige un único *becoming*, en un sitio estructural: por ejemplo, la transición (tipo 2) o la
     entrada de B (tipo 3 o 6).
  2. Escribe la unidad con las señales (T2) de su **primera** función: idea básica en la tónica,
     acompañamiento de A.
  3. A mitad de la unidad, cambia **una** señal cada compás: primero la armonía (dominante
     secundaria), luego la agrupación (fragmentación), luego la textura.
  4. Que no haya cesura entre las dos funciones: el oyente debe descubrir que ya está en otra parte
     de la forma.
  5. Comprueba que antes del *becoming* la norma está clara; si todo es ambiguo, el *becoming* no se
     oye.
- **Error que evita.** Las secciones yuxtapuestas, con sus juntas a la vista (defecto 26), y la forma
  como «casillas» que se van llenando. El *becoming* es lo contrario del bloque.
- **Cómo se mide.** Es difícil de medir de forma directa. Se puede ver que en la junta declarada no
  haya ni silencio general ni cambio simultáneo de más de 2 ejes de la matriz de contraste, y que las
  señales de función (T2) cambien de forma escalonada a lo largo de 4–8 compases. El crítico lo juzga.

### T28. La transformación temática y la apoteosis lírica

- **Qué es.** Es la técnica romántica de Liszt y Berlioz: **el mismo tema con otro carácter**. Lo
  que cambia es el ritmo, el tempo, la armonía, el registro y la textura; lo que se queda, la
  secuencia de alturas. Lo lírico se vuelve marcha, la amenaza se vuelve himno. Su forma extrema es
  la **apoteosis**: el tema lírico (casi siempre el de B) vuelve al final, transfigurado, en *f*, en
  el registro amplio y en la tónica. Es distinta de la variación que desarrolla
  (`composicion-global.md` §1): no deriva temas nuevos, sino que *rehace el carácter* del mismo tema.
- **Receta.**
  1. Escoge el tema que se transformará; suele ser el más lírico.
  2. Define 2–3 caracteres: el original, uno intermedio (en el medio, fragmentado o en menor) y el
     final (apoteosis o, al revés, disolución).
  3. Para cada transformación, cambia al menos 3 de estos 5: ritmo, compás, modo, registro y textura.
  4. La apoteosis va en la tónica, y es la cima reservada de registro y de dinámica
     (`composicion-global.md` §3).
- **Ejemplo real.**
  - Liszt, *Les Préludes*: el tema pastoral se vuelve marcha guerrera en el final.
  - Berlioz, *Sinfonía fantástica*: la *idée fixe*, de melodía amorosa en el I a parodia grotesca en
    el V.

  Lo recogen los manuales de forma romántica.
- **Error que evita.** El regreso que es «el mismo con otro acompañamiento» (regreso variado de
  `forma.md` §6, que es necesario pero insuficiente) y la coda que no tiene nada nuevo que decir.
- **Cómo se mide.** Se comparan dos apariciones del tema: las alturas deben coincidir en ≥ 70 % de
  los intervalos, y deben cambiar ≥ 3 de los 5 ejes. El analizador ya mide ritmo, registro, textura y
  modo.

---

## IX. Codas

### T29. La coda como «después del final», con su propio inicio, medio y final

- **Qué es.**
  - Caplin distingue la **codetta** (1–4 compases tras una cadencia, que prolongan la tónica) de la
    **coda** (una sección tras el final de la obra propiamente dicha). La coda es una función de marco
    («después del final»), pero tiene dentro su propio inicio, medio y final.
  - Kerman («Notes on Beethoven's Codas», 1982) insiste en que la coda se define por su **sitio**, no
    por una función única, y en que cumple muchas.
  - Huguet (2024) lo aplica al rondó-sonata: tras el último episodio hay un espacio «post-reexposición»
    con expansiones (que retrasan el cierre y suelen acabar en V), el último estribillo (que cierra en
    la tónica) y la coda (armónicamente limitada a la tónica).
- **Receta (coda de 8–15 % de la obra).**
  1. **Inicio de la coda**: la cabeza del tema principal (o del estribillo), a menudo sobre un pedal
     de tónica o con un color nuevo (IV, ♭VII).
  2. **Medio de la coda**: una breve digresión, una pregunta: ♭VI, la napolitana o un giro a IV/iv,
     que es la última inestabilidad. O un recuerdo de B o del episodio central (T30).
  3. **Final de la coda**: la cadencia más fuerte de la obra (ECP o CAP con la melodía en la tónica);
     liquidación (T9); 1–3 compases post-cadenciales.
- **Ejemplo real (corpus).** La coda de op. 13, III (cc. 182–210), es el modelo completo:
  - inicio: la figura de tresillos del episodio B (cc. 182–189), con el bajo do–si–do–si♭;
  - medio: la fórmula cadencial i–iv–V–i repetida (cc. 194–197), la napolitana re♭ en *ff* (c. 198),
    una escala que cae desde fa6 hasta mi♭3 (cc. 199–200) sobre el V7 de la♭, y el estribillo en la♭,
    *p* y luego *pp* (cc. 203–206);
  - final: la sexta aumentada alemana (la♭–do–mi♭–fa♯, cc. 206–207), su resolución sobre sol en
    *ff* (c. 208), una escala que baja desde fa6 sobre el V (c. 209) y el acorde final (c. 210).
- **Error que evita.** La «coda de dos acordes» (ya en `caracteres.md`) y la coda que repite el final
  del último regreso con más *rit.* Una coda sin medio es solo una cadencia larga.
- **Cómo se mide.**
  - Longitud de la coda / longitud total, entre el 8 y el 25 %: el *alla turca* llega al 24 %, op. 13,
    III, al 14 %.
  - Que la coda tenga al menos un acorde fuera de la tónica y la dominante (♭VI, N, iv).
  - Que contenga la cabeza del tema principal.
  - Que termine con la CAP más fuerte de la obra (T25).

### T30. Las funciones compensatorias: qué resuelve la coda

- **Qué es.** La coda **compensa** lo que la obra dejó pendiente (Kerman). Rosen lo describe como
  realizar el potencial dinámico que quedaba, y no como «recoger». Las cosas pendientes típicas:
  - la **promesa** (`composicion-global.md` §2), la nota extraña que aún no se ha explicado;
  - la **región lejana** del medio, que no se ha reconciliado con la tónica;
  - el **tema de B**, que no ha sonado en la tónica (T24);
  - la **cima de registro**, que no se ha alcanzado;
  - la **disonancia métrica**, sin resolver (T17);
  - la **subdominante**: la exposición insiste en la dominante, y la coda equilibra con IV, iv o
    plagales (es una tradición que Rosen y Caplin señalan).
- **Receta.**
  1. Antes de componer la coda, haz la lista de lo pendiente: repasa el plan y la particella.
  2. Elige 1–2 pendientes y dales una frase cada uno en la coda.
  3. El recuerdo de una región lejana, en la coda, va *sin cadencia*. Si cadenciara, reabriría la
     forma (Huguet).
  4. Termina con la subdominante antes de la última dominante (iv–V–I o IV–V–I) o con un plagal
     tras la CAP.
- **Ejemplo real.**
  - Op. 13, III, cc. 203–206 (corpus): el estribillo en la♭ (♭VI), *p*–*pp*, sin cadencia en la♭.
    Recuerda la región del episodio C; según Huguet, también su contrapunto en décimas. La sexta
    aumentada del c. 207 lo reconduce a do. Es la compensación de la región lejana.
  - Dvořák, op. 75 n.º 1, coda (cc. 73–80): el sol♭ (♭6) del episodio B vuelve en la melodía (c. 75),
    dentro de un acorde disminuido (la–mi♭–sol♭), y se resuelve en fa (c. 77).
    Es la compensación de la promesa.
- **Error que evita.** La coda que repite el estribillo por tercera vez. La coda que introduce un
  tema nuevo sin relación con nada. La coda que cadencia en la región lejana y deja la obra abierta.
- **Cómo se mide.** Se cruza la lista de pendientes del plan (`[concepto]`: promesa, región, B,
  cima) con lo que contiene la coda. Aviso si la coda no toca ninguno.

### T31. El gesto de cierre: liquidación final, registro y silencio

- **Qué es.** Los últimos 4–8 compases son una sección con oficio propio. Pueden hacer:
  - la **liquidación final** del motivo (T9);
  - la **expansión del registro**: los extremos se abren, el bajo baja a la tónica grave y la
    melodía llega a la tónica aguda o grave;
  - la **cadencia definitiva**: ECP o la CAP más larga;
  - un **gesto final** propio del carácter: los acordes de *stretta*, el *morendo*, el pizzicato.

  En los finales lentos, la liquidación es descendente y se apaga. En los rápidos, es una
  aceleración que se «estrella» en la tónica.
- **Receta.**
  1. Decide el tipo: *morendo* (lento, lírico) o *stretta* (rápido, danza).
  2. *Morendo*: la melodía baja por grados a la tónica en el registro grave, el acompañamiento se
     reduce a la tónica, y queda un último eco del motivo (2–3 notas) en el registro agudo, o
     ninguno.
  3. *Stretta*: el ritmo de superficie, más rápido; una escala o un arpegio que recorre todo el
     registro; 2–3 acordes de tónica en *ff* con silencios entre ellos.
  4. El último acorde, en la tónica, con la tónica en la melodía (`forma.md` §8).
- **Ejemplo real.**
  - *Stretta*: op. 13, III, cc. 208–210: la llegada a sol en *ff*, una escala que cae desde fa6
    hasta si4 sobre el V y el acorde de do menor en el grave (do2–do3), con do5 arriba.
  - *Morendo*: Dvořák, op. 75 n.º 1, cc. 77–80: notas largas en fa4 y si♭3, y el acorde de tónica en
    el registro medio.
- **Error que evita.** El final «hundido» (defecto 24), el final abierto que «no supo terminar»
  (`forma.md` §8) y el final de *stretta* sin la escala que abre el registro.
- **Cómo se mide.** En los últimos 4 compases: ámbito total (debe ser el máximo de la obra o casi);
  dirección de la melodía; densidad de ataques (subiendo en la *stretta*, bajando en el *morendo*);
  bajo final en la tónica.

---

## X. Proporciones

### T32. Proporciones medidas, compensación y la sección áurea con cautela

- **Qué es.** Las proporciones de una obra real no son un número mágico: son un **equilibrio** entre
  la tónica y la no tónica, y entre la tensión y su resolución. Rosen lo formula como equilibrio
  tonal: cuanto más larga y más lejana es la parte inestable, más tónica hace falta después.

  Las medidas de nuestro corpus:

  | Obra | Total | Primera A | Regresos de A | Medio más lejano | RT | Coda | Compases en la tónica |
  |---|---|---|---|---|---|---|---|
  | Beethoven, op. 13, III | 210 | 17 (8 %) | 17, 14, 12 | C en la♭: 28 (13 %) | 4 y 14 (+ 4 antes del último) | 29 (14 %) | ≈ 60 % (A, B en do mayor y coda) |
  | Dvořák, op. 75 n.º 1 | 80 | 32 (40 %) | 8, 8 | B: 12 + 12 (30 %) | 4 (cc. 41–44) | 8 (10 %) | ≈ 70 % |
  | Mozart, K. 331, III (`caracteres.md`) | 127 | 24 (19 %) | 24 | C: 24 (19 %) | — | 31 (24 %) | — |

  Tres reglas salen de los datos:
  1. El primer A es largo en la pieza lírica (40 %) y breve en el rondó rápido (8 %), pero **sus
     regresos siempre menguan o se mantienen** (T15).
  2. **La coda ocupa entre el 10 y el 25 %.** La nuestra, a menudo, el 3–5 %.
  3. **La tónica ocupa más de la mitad** de la obra; lo lejano, el 15–30 %.

  **La sección áurea (0,618).** Se ha defendido en Debussy y en Bartók (Howat, Lendvai), pero en el
  repertorio clásico-romántico casi siempre es una lectura a posteriori con margen de error grande.
  Sirve como orientación, porque coincide con la regla del clímax al 60–75 % (`forma.md` §4), pero
  no como norma.
- **Receta.**
  1. Calcula los compases totales (`forma.md` §4).
  2. Reparte con estas cuotas: tónica ≥ 50 %; lo lejano (el medio) 15–30 %; la coda 10–15 % (lírico)
     o 15–25 % (rápido o dramático); las RT, 3–7 %.
  3. Compensación: si el medio dura más del 25 % o llega a una región lejana, alarga la coda y la RT
     en la misma medida.
  4. Coloca el clímax en el 60–75 % y comprueba que no caiga dentro de la coda (salvo una
     apoteosis, T28).
- **Error que evita.** Nuestra coda «de 2 compases» y la obra que se queda la mitad del tiempo fuera
  de la tónica sin compensarlo.
- **Cómo se mide.** Todo es contable con las secciones del plan y el cifrado: % de cada función, %
  en la tónica, coda / total, RT / medio. Aviso si la coda es < 8 %, la tónica < 45 % o el último
  regreso > 75 % del primer A.

### T33. Cuándo volver: la distancia de memoria

- **Qué es.** El oyente recuerda el tema durante un tiempo limitado. Si el regreso tarda demasiado,
  no se oye como regreso, sino como «otra vez lo del principio». Si tarda poco, no da tiempo a echarlo
  de menos. En piezas de 2–5 minutos, el primer regreso suele llegar entre el 35 % y el 60 % de la
  obra, y tras 40–90 segundos de otra cosa.
- **Receta.**
  1. Calcula en segundos (compases × pulsos ÷ tempo × 60) el tiempo entre el final de A y su
     regreso. Apunta a 40–90 s; más de 2 minutos solo en obras más largas.
  2. Si el medio tiene que ser largo, recuerda el tema a mitad de camino: una falsa entrada en otra
     región (pre-núcleo, T8) o la cabeza del tema en la RT (T22).
- **Ejemplo real.** En op. 13, III (♩ = 216 en el corpus, 4 negras por compás: unos 1,1 s por
  compás), el estribillo vuelve en el c. 62, a unos 68 s, y en el c. 121, unos 65 s después. Dvořák, op. 75 n.º 1, vuelve a
  A en el c. 45, a los 12 compases de empezar B.
- **Error que evita.** La sección B de 2 minutos en una pieza de 4 sin ningún recuerdo del tema: el
  regreso no se reconoce.
- **Cómo se mide.** Con el tempo del plan y los compases: los segundos entre apariciones del tema
  principal. Aviso si pasan > 90 s sin ninguna cabeza del tema.

---

## XI. Tópicos y dramaturgia

### T34. Los tópicos como señales de función

- **Qué es.**
  - Ratner (*Classic Music*, 1980) catalogó los **tópicos**, figuras de estilo reconocibles para el
    público del XVIII. Unos son **tipos** (danzas: minueto, contradanza, gavota, siciliana,
    sarabanda, marcha, giga, Ländler) y otros **estilos**: cantado, brillante, docto o estricto
    (contrapunto), *Sturm und Drang*, fanfarria, caza, pastoral, musette, turco, obertura francesa,
    *Empfindsamkeit*, lamento, *ombra*.
  - Agawu (*Playing with Signs*, 1991) los une con la forma. Los tópicos son la cara «hacia fuera»
    (lo que la música evoca) y el paradigma **inicio–medio–final** es la cara «hacia dentro» (la
    sintaxis). Ciertos tópicos tienden a ciertas funciones.
  - Mirka (*The Oxford Handbook of Topic Theory*, 2014) amplía el repertorio y lo sistematiza.
  - En el romanticismo hay tópicos nuevos: coral, nana, nocturno, canción popular, lo heroico, lo
    elegíaco.

  Afinidades típicas entre tópico y función:

  | Función | Tópicos que la refuerzan |
  |---|---|
  | Inicio, «antes del comienzo» | fanfarria o llamada, obertura francesa, pastoral sobre pedal |
  | Tema principal | estilo cantado (lento), danza (rápido) |
  | Transición, desarrollo | estilo brillante (escalas, figuración), docto (imitación), *Sturm und Drang* |
  | Tema secundario | estilo cantado, *Empfindsamkeit*, pastoral |
  | RT | llamada de trompa, notas repetidas, recitativo |
  | Coda, cierre | coral, pastoral o musette sobre pedal de tónica, fanfarria final, marcha |
- **Receta.**
  1. Asigna un tópico por sección en la matriz de contraste (`composicion-global.md` §5), como una
     columna más.
  2. Que el tópico refuerce la función de la sección (tabla de arriba).
  3. Un **cambio de tópico** dentro de una sección marca una subfunción: el estilo docto que entra en
     la continuación es una señal de «medio».
  4. Como mucho, 4–5 tópicos por obra; más, y es un «muestrario» (defecto 9).
- **Ejemplo real.**
  - Mozart, Sonata K. 332, I, en la lectura clásica de Allanbrook: el comienzo encadena estilo cantado,
    estilo docto (imitación), llamadas de trompa y un *Sturm und Drang* en re menor. Cada cambio de
    tópico coincide con una articulación de la forma.
  - Mendelssohn, op. 16 n.º 2 (corpus): la llamada de notas repetidas (cc. 1–4) funciona como señal
    «antes del comienzo» y vuelve para abrir la transición (cc. 17–20).
- **Error que evita.** El carácter único de principio a fin (todo «cantado») y, al otro extremo, el
  cambio de carácter sin función: el muestrario.
- **Cómo se mide.** Algunos tópicos se detectan por rasgos: notas repetidas en la tríada (fanfarria),
  imitación entre voces (docto), pedal con bordaduras (musette), escalas rápidas (brillante), bajo de
  lamento. Se puede añadir un campo `topico` por sección en el plan y comprobar el rasgo principal.

### T35. Tropos, géneros expresivos y arquetipos narrativos

- **Qué es.** Hay tres ideas para dar a la obra un **argumento** más allá de la sucesión de
  secciones:
  - **Tropo** (Hatten, 2004): dos tópicos combinados en un mismo pasaje dan un sentido que ninguno
    tiene solo. Por ejemplo, una danza en un contexto de lamento, o un coral sobre una figura agitada.
  - **Género expresivo** (Hatten, *Musical Meaning in Beethoven*, 1994): la obra entera recorre una
    trayectoria emocional reconocible: de lo trágico a lo triunfal, de lo trágico a lo trascendente,
    o lo pastoral. Hatten la apoya en la **marcación**: lo marcado (menor, disonante, inesperado)
    frente a lo no marcado.
  - **Arquetipos narrativos** (Almén, *A Theory of Musical Narrative*, 2008, a partir de Frye): un
    orden establecido frente a algo que lo transgrede. Hay cuatro desenlaces:
    - romance: el orden vence a la transgresión;
    - tragedia: la transgresión es vencida;
    - ironía: el orden fracasa;
    - comedia: la transgresión triunfa y se integra.
- **Receta.**
  1. En `[concepto]`, elige un arquetipo y un género expresivo.
  2. Define qué es el «orden» (A, la tónica, el tópico principal) y qué es la «transgresión» (la
     promesa, la región lejana, B, la disonancia métrica).
  3. Haz que el desenlace se decida en el último regreso y en la coda (T25, T30).
  4. Pon un tropo en el sitio clave (el clímax o la coda): dos tópicos de la obra a la vez.
- **Ejemplo real.**
  - Beethoven, Sinfonía n.º 5: el ejemplo canónico de lo trágico a lo triunfal.
  - Op. 13, III: el estribillo en do menor y el episodio B, que vuelve en do **mayor** (cc. 135–170),
    pero el final se decide en menor. Es un intento de «romance» que fracasa en la coda, con la
    napolitana y el *ff* en menor: un desenlace trágico.
- **Error que evita.** La obra «sin argumento», bien hecha pero sin que nada esté en juego. Es la
  queja de originalidad (3) de nuestras críticas.
- **Cómo se mide.** No se mide con números. Se declara en el plan y el crítico comprueba si las notas
  lo cumplen; lo que sí se puede comprobar es que el modo y la región del último regreso y de la coda
  son los que pide el arquetipo.

---

## XII. Formas románticas: ternaria grande, rondó y piezas de carácter

### T36. La ternaria grande: tema interior de tipo trío o de tipo episodio

- **Qué es.** Caplin describe la ternaria grande (A–B–A'), que es la forma de casi todos los
  movimientos lentos y de las piezas de carácter: un **tema principal** (A, apretado, a menudo una
  ternaria pequeña, T5), un **tema interior** (B), una **RT**, el **regreso** (A', a menudo abreviado
  y variado) y una **coda**. El tema interior puede ser de dos tipos:
  - **tipo trío**: B es un tema cerrado, apretado, con su propia forma (otra ternaria pequeña), en una
    región cercana (IV, la relativa, el homónimo). Es el contraste de *personaje*;
  - **tipo episodio**: B es laxo, de desarrollo (T8), inestable, sin cadencia propia firme. Es el
    contraste de *movimiento*.
- **Receta.**
  1. Decide el tipo de B según el carácter: trío para la danza, el minueto, el scherzo y la romanza
     de dos personajes; episodio para la elegía, el nocturno agitado y la balada.
  2. Si es trío: forma completa, con repeticiones (escritas), una cadencia fuerte en su región, y
     una RT clara después.
  3. Si es episodio: modelo–secuencia–fragmentación, el clímax de la obra al final de B, y RT.
  4. A' se comprime (T15) y se transforma (`forma.md` §6, T28). La coda compensa (T30).
- **Ejemplo real.**
  - Beethoven, op. 69, II (en el corpus): un scherzo con trío, de B tipo trío.
  - Brahms, Intermezzo op. 118 n.º 2: el B (desde c. 49 aprox., en fa♯ menor, con un canon) nace del
    motivo de A, pero tiene forma propia. Es un trío que deriva de A, como pide la variación que
    desarrolla.
  - Chopin, nocturnos con un B agitado (op. 15 n.º 1, op. 48 n.º 1): B de tipo episodio.
- **Error que evita.** El B que no es ni una cosa ni otra: un tema nuevo, sin forma propia y sin
  movimiento (defecto 10: «B no contrasta»).
- **Cómo se mide.** Por B: índice de laxitud (T3), nº de CAP en su región y si tiene repetición
  interna. Se compara con el tipo declarado.

### T37. Piezas de carácter y rondó lírico: cinco plantillas

- **Qué es.** Las formas reales de las piezas de 2–5 minutos del XIX, que amplían la tabla de
  `forma.md` §3:

  | Plantilla | Esquema | Rasgos de oficio | Ejemplo |
  |---|---|---|---|
  | **Nocturno** | (prefijo) A A' B A'' coda | A ornamentado en cada regreso; B agitado (episodio) o coral; coda sobre pedal de tónica; a veces una cadencia (*fioritura*) antes del final | Chopin, op. 9 n.º 2 (a vuelve cada vez más ornamentado) |
  | ***Lied ohne Worte*** | prefijo A A' B A'' coda | el prefijo da la figura de acompañamiento que no se abandona; melodía con forma de canción (AABA, T6); la coda repite el prefijo | Mendelssohn, *Lieder ohne Worte* |
  | **Intermezzo** | A (ternaria pequeña) B (derivada de A) A' coda | B sale del motivo de A (cambio de modo o de métrica); A' con contracanto nuevo | Brahms, op. 118 n.º 2 |
  | **Rondó lírico (ABABA)** | A B A' B' A'' coda | A largo la 1.ª vez y comprimido después; B' con otro bajo; coda con el color de B | **Dvořák, op. 75 n.º 1** (corpus, abajo) |
  | **Rondó-sonata (final)** | A B A C A B' A coda | B vuelve en la tónica (T24); RT cada vez más larga; coda con un estribillo en ♭VI | **Beethoven, op. 13, III** (corpus) |
- **Ejemplo real con todos los compases.** Dvořák, op. 75 n.º 1 (80 compases, si♭ mayor, corpus):
  - **A** (cc. 1–32): un período de 16 (antecedente cc. 1–8, que acaba en sol sobre vi;
    consecuente cc. 9–16), repetido con otra figura en el piano (cc. 17–32). El bajo de la tónica va
    tenido en el c. 1.
  - **B** (cc. 33–44): el lado bemol (la♭5, c. 33) y re mayor como V de sol menor (cc. 35–36), hasta
    un pedal de fa con la bordadura sol♭ (cc. 41–44).
  - **A'** (cc. 45–52): solo el consecuente, sobre un **bajo que baja por grados** (si♭3–la3–sol3–fa3,
    cc. 45–48) donde A tenía la tónica tenida. El do5 se cambia por do♯5 en el c. 49. La CAP llega al
    si♭3 grave (c. 52).
  - **B'** (cc. 53–64): la misma melodía de B, con otro bajo (cc. 54–55).
  - **A''** (cc. 65–72): el consecuente otra vez, con un re♭ cromático en el acompañamiento (c. 65).
  - **Coda** (cc. 73–80): el ♭7 (la♭5) y el ♭6 (sol♭5) del episodio B, liquidación hacia fa4 y si♭3
    y el acorde final.

  En 80 compases hay compresión de regresos (T15), un regreso reharmonizado, la promesa compensada
  en la coda (T30) y un *morendo* (T31).
- **Receta.** Elige la plantilla en F1/F3 según el carácter (`caracteres.md`) y la duración; anota
  qué técnica de este documento cumple cada sección (la columna «rasgos de oficio»).
- **Error que evita.** Usar la ternaria A–B–A' para todo (lo hace nuestro `forma.md` por defecto) y
  no aprovechar el rondó lírico, que es la forma que más regresos variados permite en poco tiempo.
- **Cómo se mide.** Se comprueban la secuencia de secciones del plan frente a la plantilla y los
  rasgos de oficio de cada fila con las medidas de T15, T22, T24 y T30.

---

## XIII. Método de trabajo: el orden de las decisiones para una obra de 2 a 5 minutos

El orden importa: cada decisión limita las siguientes. Las fases son las de la skill (F1–F7). Lo que
ya está en `composicion-global.md` (promesa, línea de fondo, matriz, particella) se cita por su
número.

**Paso 0. Encargo y medida** (F1).
- Carácter, plantilla, duración y tempo → compases totales (`forma.md` §4).
- Modelo de obra real del mismo carácter: anota su esqueleto (`composicion-global.md` §7) con las
  medidas de T32: % de A, regresos, medio, RT, coda y tónica.

**Paso 1. El argumento** (F2). Antes de una sola nota:
1. arquetipo narrativo y género expresivo (T35): qué es el orden, qué la transgresión y cómo acaba;
2. la promesa (`composicion-global.md` §2) y el ***telos*** (T26): ¿hay un tema que se irá formando?;
3. **un único** procedimiento procesual (T27, el *becoming*) y en qué junta, o una única deformación
   (T25), o ninguno (y entonces la obra se apoya en la claridad);
4. lo que la coda tendrá que compensar (T30), ya desde ahora.

**Paso 2. La arquitectura** (F3).
1. Plantilla de forma (T37) y tipo de B (trío o episodio, T36).
2. Rotaciones (T24): qué orden de ideas se recorre y qué cambia en cada vuelta; si B vuelve en la
   tónica.
3. **Tabla de funciones** (T1): cada sección con su función en el nivel de la obra y la de sus frases.
4. **Mapa de laxitud** (T3): un grado de 1 a 5 por sección.
5. Proporciones (T32) y distancia de memoria (T33), en compases y en segundos.
6. Los dos puntos de llegada: la meta de la exposición y la meta de la obra (T25).

**Paso 3. El mapa tonal** (F4).
1. Regiones en la tabla de Schoenberg (T23), 2–3 como máximo, con su distancia; cuáles se
   establecen y cuáles son de paso.
2. Línea de fondo y escalones de registro (`composicion-global.md` §3).
3. Articulaciones: dónde hay SC + MC (una, T21), dónde enlace (T12) y dónde CAP.
4. Perfil del ritmo armónico por sección (T18).

**Paso 4. El ritmo de frase** (F3–F4).
1. Hipermetro por sección (T16), con las reinterpretaciones.
2. La progresión métrica (T17): dónde entra y dónde se resuelve la disonancia.
3. Las irregularidades (T19): una por tema, cada una como frase básica + procedimiento (T11, T12,
   T13).

**Paso 5. Los personajes** (F3–F5).
1. Matriz de contraste (`composicion-global.md` §5), con la columna **tópico** (T34) y la de tropo en
   el clímax o la coda.
2. La idea germinal y la tabla «de dónde sale cada tema» (`composicion-global.md` §1).
3. El tema principal, **apretado** (T3) y con forma interna (T5), y el tipo de los demás temas (T6).
4. Si hay transformación (T28): los 2–3 caracteres del tema.

**Paso 6. Las juntas** (F5–F6). Para cada junta del plan:
1. la transición: tipo, comienzo y final (T20, T21);
2. la RT: pedal, anticipación, liquidación y longitud según la distancia de la región (T22, T14);
3. el *becoming*, si toca aquí (T27).

**Paso 7. El final** (F5–F6).
1. Coda con inicio, medio y final (T29).
2. Qué compensa (T30).
3. Gesto de cierre (T31).
4. Liquidación final (T9).

**Paso 8. La particella y su revisión** (F6, `composicion-global.md` §6). A las cinco preguntas que
ya tiene, se añaden estas siete:
1. ¿Cada sección muestra al menos tres señales de su función (T2)?
2. ¿La curva de laxitud real sigue la del plan (T3)?
3. ¿Los regresos menguan (T15) y las RT crecen con la distancia (T14, T22)?
4. ¿Cada irregularidad se explica como frase básica + procedimiento (T19)?
5. ¿B vuelve en la tónica (T24)? ¿La coda compensa algo (T30)?
6. ¿La coda ocupa ≥ 10 % y termina con la llegada más fuerte de la obra (T25, T32)?
7. Si hay *becoming* o *telos*: ¿se oye la norma antes y el proceso después (T26, T27)?

**Paso 9. La textura** (F7), y solo entonces el detalle.

### Plantilla compacta para `plan.toml` (propuesta; no está implementada)

```toml
[concepto]
arquetipo = "romance"            # T35
promesa = "sol♭ (♭6): c. 9 bordadura, c. 41 pedal, c. 75 resuelve"
telos = ""                       # T26, si lo hay
proceso = "transición: tema ⇒ transición (cc. 17–24)"   # T27, solo uno
compensa = ["promesa", "B en la tónica"]               # T30

[[seccion]]
nombre = "A"
funcion = "inicio"               # T1
laxitud = 1                      # T3
hipermetro = "4 4 4 4"           # T16
topico = "estilo cantado"        # T34
ritmo_armonico = "1-1-2-2"       # T18
irregularidad = ""               # T19
llegada = "CAI c. 16"            # T25
```

---

## XIV. Comprobaciones medibles: resumen para el analizador

Ninguna está programada todavía. Todas salen del fichero de eventos, del cifrado del plan y de las
secciones del plan. Son avisos, no errores.

| Comprobación | Técnica | Medida | Aviso |
|---|---|---|---|
| `[funcion]` | T1, T2 | por sección: % de compases sobre la tónica, cambios de acorde por compás, longitud de las unidades | una sección «medio» con > 50 % sobre la tónica; una sección «inicio» con < 30 % |
| `[laxitud]` | T3, T4 | índice de 0 a 1 (longitud frente a la norma, cadencias evitadas, % sin tónica, unidades ≤ 1 compás) | curva real lejos de la del plan; A más laxa que B |
| `[liquidacion]` | T9, T31 | rasgos del motivo que sobreviven compás a compás en los últimos 8–12 | la cuenta no baja |
| `[regresos]` | T15 | longitud de cada regreso / la primera A | un regreso no final > 100 %; el último > 75 % |
| `[retransicion]` | T14, T22 | compases sobre V antes de cada regreso; cabeza del tema en la RT; bajo ♭6–5 o ♯4–5 | < 2 compases; la RT tras la región más lejana no es la más larga |
| `[cesura]` | T21 | silencios generales o una sola voz ≥ ½ compás tras V | > 2 en la obra; sin cambio de textura después |
| `[hipermetro]` | T16, T19 | hipermetro inferido frente al declarado; grupos de 3 y 5 | 0 irregularidades en 16–24 compases; > 2 por tema |
| `[metrica]` | T17 | rachas de acentos desplazados o de hemiolias | ninguna en toda la obra (en carácter rápido o agitado) |
| `[regiones]` | T23 | distancia de cada región; nº de regiones establecidas | > 3 establecidas en < 5 min |
| `[sonata]` | T24 | B (intervalos y ritmo) sobre la tónica tras el centro | B expuesto fuera de la tónica y no vuelve en ella |
| `[coda]` | T29, T30, T32 | coda / total; acordes fuera de I–V; cabeza del tema; CAP más fuerte | coda < 8 %; sin desvío; sin tema; la CAP final no es la más fuerte |
| `[proporcion]` | T32, T33 | % sobre la tónica; segundos sin el tema | tónica < 45 %; > 90 s sin la cabeza del tema |
| `[telos]` | T26 | similitud de cada sección con el tema final | no crece |

---

## Fuentes

Libros (no hay acceso al texto completo; se han usado reseñas, resúmenes y artículos de los autores):

- W. E. Caplin, *Classical Form: A Theory of Formal Functions for the Instrumental Music of Haydn,
  Mozart, and Beethoven*, Oxford University Press, 1998. Y *Analyzing Classical Form*, 2013.
- W. E. Caplin, J. Hepokoski y J. Webster, *Musical Form, Forms & Formenlehre: Three Methodological
  Reflections*, ed. P. Bergé, Leuven University Press, 2009. Incluye «What Are Formal Functions?» de
  Caplin: https://www.music.mcgill.ca/~caplin/what-are-formal-functions.pdf (no se pudo leer; la
  dirección redirige).
- J. Hepokoski y W. Darcy, *Elements of Sonata Theory: Norms, Types, and Deformations in the
  Late-Eighteenth-Century Sonata*, Oxford University Press, 2006.
- J. Hepokoski, *Sibelius: Symphony No. 5*, Cambridge University Press, 1993 (rotaciones y génesis
  teleológica).
- A. Schoenberg, *Fundamentals of Musical Composition*, Faber, 1967; *Structural Functions of
  Harmony*, 1954, ed. rev. 1969. Índice: https://is.muni.cz/el/1421/podzim2007/VH_53/Schoenberg_Structural_Functions.pdf
- W. Rothstein, *Phrase Rhythm in Tonal Music*, Schirmer, 1989.
- H. Krebs, *Fantasy Pieces: Metrical Dissonance in the Music of Robert Schumann*, Oxford University
  Press, 1999: https://academic.oup.com/book/8293
- L. G. Ratner, *Classic Music: Expression, Form, and Style*, Schirmer, 1980.
- K. Agawu, *Playing with Signs: A Semiotic Interpretation of Classic Music*, Princeton University
  Press, 1991: https://press.princeton.edu/books/ebook/9780691273624/playing-with-signs
- D. Mirka (ed.), *The Oxford Handbook of Topic Theory*, Oxford University Press, 2014.
- R. Hatten, *Musical Meaning in Beethoven*, Indiana University Press, 1994; *Interpreting Musical
  Gestures, Topics, and Tropes*, 2004.
- B. Almén, *A Theory of Musical Narrative*, Indiana University Press, 2008.
- J. Schmalfeldt, *In the Process of Becoming: Analytic and Philosophical Perspectives on Form in
  Early Nineteenth-Century Music*, Oxford University Press, 2011.
- J. Schmalfeldt, «Cadential Processes: The Evaded Cadence and the "One More Time" Technique»,
  *Journal of Musicological Research* 12 (1992), 1–52.
- S. Vande Moortele, *The Romantic Overture and Musical Form from Rossini to Wagner*, Cambridge
  University Press, 2017; *Two-Dimensional Sonata Form*, Leuven University Press, 2009.
- H. C. Koch, *Versuch einer Anleitung zur Composition*, 3 vols., 1782–1793.
- C. Rosen, *Sonata Forms*, Norton, 1980, ed. rev. 1988.
- J. Kerman, «Notes on Beethoven's Codas», en A. Tyson (ed.), *Beethoven Studies 3*, Cambridge
  University Press, 1982.
- W. J. Allanbrook, *Rhythmic Gesture in Mozart*, University of Chicago Press, 1983.

Artículos y páginas leídos:

- W. E. Caplin, «Beethoven's "Tempest" Exposition: A Response to Janet Schmalfeldt», *Music Theory
  Online* 16.2 (2010): https://www.mtosmt.org/issues/mto.10.16.2/mto.10.16.2.caplin.html
- S. Monahan, reseña de Schmalfeldt, *In the Process of Becoming*, *Music Theory Online* 17.3 (2011):
  https://mtosmt.org/issues/mto.11.17.3/mto.11.17.3.monahan.html
- S. Vande Moortele, «Sentences, Sentence Chains, and Sentence Replication: Intra- and Interthematic
  Formal Functions in Liszt's Weimar Symphonic Poems», *Intégral* 25 (2011): https://theory.esm.rochester.edu/integral/wp-content/uploads/2019/06/INTEGRAL_25_vandemoortele.pdf
  (con la tipología de M. BaileyShea, «Beyond the Beethoven Model: Sentence Types and Limits»,
  *Current Musicology*, 2004)
- F. Huguet, «Post-Recapitulatory Organization in Beethoven's Early Sonata-Rondo Finales», *Music
  Theory Online* 30.3 (2024): https://mtosmt.org/issues/mto.24.30.3/mto.24.30.3.huguet.html
- F. Samarotto, «The Body that Beats», reseña de Krebs, *Music Theory Online* 6.4 (2000):
  https://www.mtosmt.org/issues/mto.00.6.4/mto.00.6.4.samarotto.php
- Open Music Theory, «Sonata Form: Structural Points of Arrival»: https://human.libretexts.org/Bookshelves/Music/Book%3A_Open_Music_Theory/05%3A_Form_(II)_-_Other_Forms_and_Thematic_Structures/5.03%3A_Sonata_Form_-_Structural_Points_of_Arrival
- Open Music Theory, «Expansion and Contraction at the Phrase Level»: https://human.libretexts.org/Bookshelves/Music/Music_Theory/Open_Music_Theory_2e_(Gotham_et_al.)/03%3A_Form/3.04%3A_Expansion_and_Contraction_at_the_Phrase_Level
- J. P. Ito, apuntes de forma (extensiones y elisiones), Carnegie Mellon: https://www.andrew.cmu.edu/user/johnito/music_theory/Form/Form2ExtElsn/Form2NotesHMpt1.pdf
- Resumen de Koch sobre extensión e interpolación: https://bentanalysis.blogspot.com/p/ii-history-2-1750-1840.html
- «Monotonality» (Schoenberg), Wikipedia: https://en.wikipedia.org/wiki/Monotonality
- Caplin y Martin, sobre la exposición continua y la cesura media: https://www.music.mcgill.ca/~caplin/continuous-exposition-and.pdf
  (solo el resumen)
- Collins y otros, principios rotacionales y teleológicos en Falla (ya citado en `adn/falla.md`):
  https://abdn.elsevierpure.com/files/174193503/Collins_et_al_Quodlibet_PrincipiosRotacionalesY_VoR.pdf

Corpus del proyecto (compases comprobados con `herramientas/partitura_texto.py`; salida en
`salida/<pieza>/<pieza>.texto.md`):

- Beethoven, Sonata op. 13, III: `repertorio/corpus/beethoven-patetica-rondo.ly`
- Beethoven, Sonata op. 79, III: `repertorio/corpus/beethoven-op79-vivace.ly`
- Dvořák, op. 75 n.º 1: `repertorio/corpus/dvorak-op75-1.ly`
- Mendelssohn, op. 16 n.º 2: `repertorio/corpus/mendelssohn-scherzo-op16-2.ly`
