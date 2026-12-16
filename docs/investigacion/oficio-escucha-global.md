# Oficio de la escucha global: qué percibe el oyente de una obra entera

Encargo (14-12-2026). El usuario pide reunir las técnicas que hacen que una obra suene **completa,
coherente, memorable y satisfactoria**, «redonda». Nuestras obras suenan correctas, pero no
redondas. Este informe recoge lo que la psicología de la música sabe del oyente ante una obra
entera, no ante un tema suelto, y lo contrasta con lo que hacemos.

Parte de lo que ya está en `references/enganche.md`, `references/composicion-global.md`,
`melodias-que-enganchan.md`, `expectativa-melodica.md` y `memorabilidad-temas.md`. No lo repite:
lo corrige donde la evidencia lo pide y añade lo que faltaba. Hay dos temas nuevos: qué se percibe
de la forma global y la repetición a gran escala.

**Marcas**
- **[L]**: tomado de la literatura.
- **[P]**: propuesta nuestra, razonada pero sin prueba directa.
- **[M]**: medido por nosotros en el repositorio.

**Solidez de la evidencia**
- **A**: metaanálisis o muchos estudios coherentes.
- **B**: varios estudios en la misma dirección, con algún matiz.
- **C**: un estudio, encuestas retrospectivas o teoría sin prueba directa.

Donde no pude leer el texto completo de un artículo, lo digo y doy solo lo que consta en su
resumen o en fuentes secundarias.

---

## 0. En diez líneas

1. **El oyente vive la obra en ventanas cortas**, de unos 10–20 s, y de lo lejano guarda pocas
   cosas: los temas que vuelven, el arranque, el final, el pico y el gran arco de intensidad. El
   plan tonal profundo y las derivaciones motívicas sutiles casi no los oye (§2 y §3).
2. **La música que gusta repite mucho más de lo que repetimos nosotros.** Medido en el repertorio,
   entre el 24 y el 35 % de las notas de la melodía están en repeticiones literales. En nuestras
   obras rápidas, del 7 al 36 %. Lo que nos sobra es el transporte (§4).
3. **La repetición aburre cuando nada cambia alrededor y cuando no hay contraste entre una
   aparición y la siguiente.** No aburre por ser literal (§4.4).
4. **El clímax que estremece se construye sobre todo con los parámetros «secundarios»**: el
   *crescendo* largo, el registro que se abre por arriba y por abajo, la entrada de una voz y una
   armonía nueva en el punto de máxima espera. Todo ello, preparado (§5).
5. **La sensación de obra acabada** sale de sumar el cierre sintáctico, el descenso de la
   intensidad, la confirmación de la tónica y una rima con el comienzo (§8).
6. **Del recuerdo de la obra mandan el pico y el final.** La duración apenas cuenta (§8.3).

---

## 1. Las escalas de tiempo de la escucha

Lo primero que hace falta para decidir dónde invertir el esfuerzo es saber qué puede abarcar la
memoria del oyente.

| Escala | Duración | Qué se procesa | Evidencia |
|---|---|---|---|
| Presente perceptivo | ≈ 2–5 s | El motivo, el grupo rítmico: se oye «de una vez» | [L] Snyder 2000 (memoria a corto plazo de 3–5 s de media); Fraisse, según Snyder |
| Frase | ≈ 5–12 s | La frase, la cadencia y la tensión de cadencia a cadencia | [L] Snyder 2000; Bigand y Parncutt 1999 («ventana que se desliza de cadencia a cadencia») |
| Memoria tonal | ≈ 15–20 s | Pasados 15–20 s en una tonalidad nueva, la anterior se pierde | [L] Farbood 2016 |
| Sección | 30–90 s | Se recuerda por sus rasgos salientes, no nota a nota | [L] Deliège et al. 1996 («abstracción de indicios») |
| Obra | minutos | Unos pocos hitos: temas, arranque, final, pico; el arco de intensidad | [L] §3 de este informe; Rozin et al. 2004 |

**Implicación [P].** La obra se diseña en dos planos:
- **Una cadena de ventanas de 10–20 s**, en la que cada enlace tiene que entenderse (§7).
- **Una red de hitos** que unen el conjunto: el tema que vuelve, la rima entre el comienzo y el
  final, y el pico.

Lo que no se puede oír ni como cadena ni como hito (el regreso a la tonalidad de partida tras dos
minutos, la *Urlinie*, la proporción áurea) es andamio del compositor, no experiencia del oyente.

**Cómo medirlo [P].** Con el tempo de la partitura, pasar a segundos:
- la duración de cada frase (de cadencia a cadencia del plan);
- el tiempo hasta la primera repetición del tema;
- el tiempo entre dos apariciones del tema;
- el tiempo que pasa en una tonalidad que no es la principal.

En una obra de 2–3 min, una frase de 15 s o más ya pide un punto de apoyo interno (una cesura o
una repetición).

---

## 2. Expectativa a gran escala (Meyer, Huron, Narmour)

### 2.1 La obra enseña sus propias reglas (expectativa dinámica)

- **Evidencia [L].** Huron (2006) distingue la expectativa **esquemática** (el estilo), la
  **verídica** (esta obra, ya oída) y la **dinámica** (lo que la obra enseña mientras suena).
  Aconseja presentar pronto los rasgos distintivos de la obra y repetirlos a menudo, para que sus
  desvíos de la norma suenen intencionados. En el modelo IDyOM, la expectativa dinámica es el
  modelo de corto plazo (STM), y lo que aprende es justo lo que la pieza repite (Pearce 2018).
  Meyer (1956) ya lo decía a su modo: el sentido nace de la tendencia que la obra crea y luego
  inhibe, retrasa o cumple. Para que haya tendencia tiene que haber antes un patrón aprendido.
- **Regla.** La primera sección (los primeros 20–30 s) es una **lección**: presenta la célula, el
  giro firma y la textura base, y los repite. Solo así lo que viene después puede sorprender «con
  sentido».
- **Medida.** Con `expectativa.py`, la ganancia del STM (IC solo con el LTM − IC con LTM + STM) en
  la segunda mitad de la obra, no solo en el tema. Si la segunda mitad no se predice mejor que la
  primera, la obra no ha enseñado nada. Es la misma medida que la H3 de `memorabilidad-temas.md`,
  aplicada a la obra entera.

### 2.2 La anticipación da placer por sí misma

- **Evidencia [L].**
  - Salimpoor et al. (2011), con PET y fMRI: se libera dopamina en el núcleo caudado **durante la
    anticipación** de los picos y en el *nucleus accumbens* **en el pico**. Son dos fases
    distintas de la recompensa, y las dos placenteras.
  - Blood y Zatorre (2001): los «escalofríos» activan los circuitos de recompensa.
  - La respuesta de tensión de ITPRA (Huron 2006) es la misma idea, vista desde la teoría.
- **Regla.** El pico no basta: hay que **dar tiempo a esperarlo**. Antes del clímax, una
  preparación que el oyente reconozca como tal: pedal, secuencia que sube, *crescendo* largo,
  aceleración del ritmo armónico. Tiene que durar varias ventanas de frase, no un compás.
- **Medida [P].** Compases y segundos de subida sostenida de la curva de tensión (§6.3) antes del
  compás del `[climax]` del plan. Orientativo: ≥ 15 s o ≥ 2 frases.

### 2.3 Sorpresa sobre un fondo cierto, también a gran escala

- **Evidencia [L].**
  - Gold et al. (2019): el agrado sigue una U invertida con la sorpresa y con la incertidumbre,
    y hay interacción: en contextos inciertos se prefiere lo previsible.
  - Cheung et al. (2019), con 80 000 acordes de canciones: el placer es alto con sorpresa alta en
    contexto cierto, o con sorpresa baja en contexto incierto.
  - Huron (2006): una cadencia rota sigue sorprendiendo aunque se sepa que viene, porque la
    expectativa esquemática no se apaga.
- **Regla.** Una sorpresa a escala de obra (una tonalidad lejana, un silencio, la cadencia
  evitada) solo funciona tras una **pauta establecida al menos dos veces**. Por ejemplo, la
  cadencia rota golpea si las dos cadencias anteriores del mismo tema fueron perfectas. Esto
  refina el «máximo 1 sorpresa por sección» de `enganche.md` §2: lo que importa no es cuántas
  hay, sino que **cada una tenga detrás su pauta**.
- **Medida [P].** Para cada sorpresa marcada en el plan, ¿cuántas veces sonó antes, en la obra, la
  versión «normal» de ese mismo lugar (la misma cadencia, el mismo giro)? Objetivo: ≥ 2.

### 2.4 Narmour: implicación, realización y cierre

- **Evidencia [L].** El modelo de implicación y realización (Narmour 1990) predice qué nota sigue
  a un intervalo. Schellenberg (1997) lo redujo a dos factores: proximidad y retorno tras el salto
  (ya en `expectativa-melodica.md`). Lo que interesa aquí es su teoría del **cierre**: un
  intervalo deja de implicar continuación cuando coinciden varios factores. Esos factores son un
  silencio o una nota larga, un acento métrico, la resolución de una disonancia, el cambio de
  dirección y un intervalo menor que el anterior.
- **Regla.** Cuantos más factores de cierre coinciden, más fuerte es la cesura. Hay que graduarlos:
  - pocos, dentro de la frase;
  - varios, en las cadencias de sección;
  - **todos**, en el final (§8).
- **Medida [P].** Un índice de cierre por cadencia: cuántos de los 5 factores de Narmour cumple su
  última nota, más el tipo de cadencia del plan. La cadencia final debe tener el índice máximo de
  la obra.

---

## 3. Qué percibe el oyente de la forma global y qué no

Es la pregunta decisiva para saber dónde invertir el esfuerzo. Levinson (1997, *Music in the
Moment*) defendió el **concatenacionismo**: la comprensión musical básica es seguir el presente y
sus enlaces inmediatos, oyendo un poco hacia atrás y hacia delante. Según él, la conciencia de la
forma a gran escala aporta poco al valor de la experiencia. Kivy (2001) le respondió que el oyente
formado sí disfruta de la arquitectura. Los experimentos dan la razón a una **versión moderada**
de Levinson.

### 3.1 Lo que el oyente **no** percibe (o percibe muy poco)

| Estudio | Qué se manipuló | Resultado |
|---|---|---|
| Cook 1987 | Seis piezas de piano, de 30 s a 6 min, terminadas en su tonalidad o en otra | El efecto del cierre tonal es débil y solo aparece en lapsos cortos, mucho menores que la duración de una obra |
| Marvin y Brinkman 1999 | Piezas con modulación; oyentes expertos (estudiantes de teoría) | Incluso los expertos fallan a menudo al decidir si la obra acaba en la tonalidad de partida cuando hay modulación entre medias |
| Farbood 2016 | Regreso a la tonalidad inicial tras distintos tiempos en otra | La tonalidad anterior se retiene unos 15–20 s; no hay pruebas de que dure más |
| Karno y Konečni 1992 | Mozart, Sinfonía K. 550/I con las secciones reordenadas | La preferencia apenas cambia |
| Gotlieb y Konečni 1985 | Variaciones Goldberg en otro orden | El orden no afecta a la valoración |
| Tillmann y Bigand 1996 | Bach, Mozart y Schoenberg troceados y tocados con los trozos en orden inverso | Los juicios de expresividad casi no cambian |
| Eitan y Granot 2008 | Mozart K. 280/I y K. 332/I frente a híbridos que mezclan secciones de los dos, con la forma y el plan tonal intactos | Ningún grupo prefiere los originales, ni tras varias escuchas. Los músicos tienden incluso a preferir los híbridos. La «unidad orgánica» no pesa en el juicio |
| Bigand y Parncutt 1999 | Secuencias largas de acordes en las que se realza la estructura global o la local | La tensión depende sobre todo de lo local, de cadencia a cadencia. El modelo jerárquico ajusta bien, pero porque capta las cadencias, no la jerarquía de fondo |
| Tan, Spackman y Peaslee 2006 | Piezas de piano intactas frente a «patchwork» (trozos de tres obras), escuchadas varias veces | Las intactas empiezan con más unidad percibida y más agrado. Con la repetición, las «patchwork» suben y las intactas bajan; tras cuatro escuchas las superan. Los autores concluyen que el oyente no seguía las relaciones temáticas (solo leí el resumen y fuentes secundarias) |

### 3.2 Lo que el oyente **sí** percibe

| Estudio | Resultado |
|---|---|
| Lalitte y Bigand 2006 | Con obras de pop y contemporáneas troceadas en unos 28 fragmentos y reordenadas sin rupturas locales: sensibilidad **moderada** a la estructura global, en músicos y no músicos por igual. Los oyentes detectan los **enlaces incoherentes** entre fragmentos |
| Granot y Jacoby 2011 y 2012 | Rompecabezas con 10 segmentos de Mozart K. 570/I y 8 de Haydn Hob. XVI:34/I. Se percibe la sensibilidad al esquema A–B–A' en torno a una sección central inestable, la «direccionalidad» del conjunto, los **gestos de apertura y de cierre**, la semejanza temática y los indicios de superficie. **No** hay sensibilidad a la estructura armónica global |
| Pollard-Gott 1983 | Con escuchas repetidas de una sonata de Liszt, los oyentes pasan a agrupar los pasajes **por tema**. Los conceptos temáticos emergen con la familiaridad |
| Deliège et al. 1996 | El oyente abstrae «indicios» salientes (un ritmo, un giro, un timbre) y con ellos se hace un mapa aproximado de la obra |
| Clarke y Krumhansl 1990; Krumhansl 1996 | La segmentación es fiable y coincide entre oyentes. Las fronteras caen donde cambian a la vez varios parámetros de superficie, y las ideas nuevas aparecen en esas fronteras (Mozart K. 282). La tensión percibida sigue a la armonía, la dinámica y el registro |
| Lerdahl y Krumhansl 2007 | El modelo de tensión de *Tonal Pitch Space* predice bien la tensión que dicen los oyentes. El modelo combina la distancia armónica en el árbol prolongacional, la disonancia de superficie y las atracciones melódicas. No pude leer los resultados completos; ver el contraste con Bigand y Parncutt en §6 |
| Rozin et al. 2004 | El recuerdo afectivo de una pieza depende sobre todo de su **pico**, y apenas de su duración («desatención a la duración»). No es la suma de los momentos |

### 3.3 Balance: dónde merece la pena invertir

| Se percibe y pesa | Se percibe poco o nada como tal |
|---|---|
| El **tema que vuelve** y se reconoce (§4) | El regreso a la **tonalidad** de partida tras más de 20 s |
| Cada **enlace** entre secciones: si se entiende o «salta» (§7) | La **línea de fondo** schenkeriana y su descenso |
| El **arranque** y el **final** como gestos retóricos (§8) | Las **proporciones** (áurea, simetrías de compases) |
| El **pico** y su preparación (§5) | La derivación motívica **sutil**: que el tema B salga por inversión de A si no se oye |
| El **arco de intensidad** (dinámica, registro, densidad) | El **orden** de las secciones, mientras cada enlace funcione |
| El **contraste** de B y la **vuelta** de A' | La unidad «orgánica» por debajo de la superficie |

**Qué corrige esto en lo que hacemos.** `composicion-global.md` pone en primer plano técnicas de
analista: la línea de fondo (§3), la idea germinal con su tabla de derivaciones (§1) y la promesa
(§2). La evidencia dice que **solo cuentan en la medida en que producen algo audible en la
superficie.**
- **La promesa funciona** porque es una **recurrencia saliente**: una nota extraña que vuelve en
  los puntos clave. Es repetición de un hito, y por eso la valoró el crítico en la Humoresque.
- **La idea germinal funciona** si los temas comparten algo que se oye: el ritmo, el contorno o el
  intervalo firma en la misma posición métrica. No funciona si la relación solo existe en la
  tabla.
- **La línea de fondo sirve al compositor** para ordenar los registros y las cimas. Su valor para
  el oyente es la escalera de cimas (que **sí** se oye como arco de intensidad), no el 3–2–1.
- **La matriz de contraste** acierta en lo esencial, porque el contraste A–B–A' sí se percibe.
  Pero ha de complementarse con lo que el oyente juzga de verdad: **la calidad de cada enlace**.
  Las quejas del usuario («algún cambio que no entendí», «me gustó hasta los 55 segundos») son
  fallos de enlace, no de arquitectura.

**Regla.** El esfuerzo global va a cuatro cosas, en este orden:
1. un tema reconocible, repetido y transformado de forma audible;
2. enlaces que se entienden;
3. un arranque y un final con retórica clara;
4. un pico bien preparado dentro de un arco de intensidad.

El plan tonal y las derivaciones profundas se mantienen como herramienta, sin esperar que el
oyente los «oiga».

**Medida [P].** Una prueba de «concatenación» con `evaluacion_ciegas.py`: la obra entera frente a
la misma obra con dos secciones intercambiadas en el mismo punto de enlace. Si el usuario no
distingue ni prefiere el original, la arquitectura no está aportando nada audible. En ese caso, el
esfuerzo debe ir a los enlaces y a los hitos.

---

## 4. La repetición

### 4.1 Cuánto repite la música que gusta

- **Evidencia [L].**
  - Ollen y Huron (2004), con una muestra intercultural de cinco continentes y cinco siglos:
    alrededor del **94 %** de los pasajes de más de unos segundos reaparece **literalmente** en
    algún momento posterior de la obra. Lo recogen Margulis (2014) y la reseña de Albrecht (2014).
    El trabajo original es un manuscrito o una ponencia que no pude leer, así que el método exacto
    queda sin verificar.
  - Huron, según Margulis: más del 90 % del tiempo que se escucha música, es música ya oída antes.
  - Nunes, Ordanini y Valsesia (2015), con el Billboard Hot 100 de 1958 a 2012: las canciones con
    **letras** más repetitivas llegaron más a menudo al n.º 1, y antes. Lo explican por la fluidez
    de procesamiento. Es pop, pero el mecanismo es general.
  - Ockelford (2005) defiende que la repetición (la imitación de un rasgo por otro) es la base
    misma de la coherencia musical percibida.

- **Evidencia nuestra [M].** Medido con `perfil_estilo.py` (14-12-2026). La columna «literal» es el
  % de notas de la melodía en repeticiones literales; «reuso», el % de células de 4 notas que
  reaparecen; «transporte», el % de notas en secuencias (el patrón transportado).

  | Grupo u obra | Literal | Reuso | Transporte |
  |---|---:|---:|---:|
  | Barroco cantábile (8 obras, media) | 29,9 | 33,3 | 26,4 |
  | Dvořák lírico (6, media) | 24,1 | 55,2 | 19,8 |
  | Vivaldi lento (9, media) | 35,4 | 38,6 | 23,6 |
  | Romanza en sol / Largo en do / Arioso (H8, `huella-del-metodo.md`) | 0 / 14,8 / 0 | 23,6 / 9,3 / 16,9 | — |
  | **Humoresque en fa** | 10,1 | **8,0** | **42,1** |
  | **Tarantela en mi** | 7,4 | 17,5 | 23,8 |
  | **Rondó brillante** | 25,0 | 36,9 | 32,2 |
  | **Csárdás** | 36,1 | 21,7 | 21,5 |

  **Lectura.** Salvo el Rondó y la Csárdás, **repetimos poco y transportamos mucho**. La
  Humoresque es el caso extremo: el 42 % de su melodía es transporte (secuencias) y solo el 8 % de
  sus células vuelve. «Cambia» en la superficie y no se fija nada. El corpus es de tiempos lentos y
  nuestras cuatro obras son rápidas, así que la comparación es orientativa.
  
  El orden de preferencia del usuario (Rondó > Tarantela > Humoresque) coincide con el del reuso
  de células (36,9 > 17,5 > 8,0). La Csárdás repite mucho y le gustó menos que el Rondó, pero su
  escucha señaló otros problemas: el tempo y el lento en el grave. Son cuatro puntos: es una
  pista, no una prueba.

### 4.2 Por qué gusta la repetición

1. **Mera exposición (A).** Zajonc (1968) mostró que la exposición repetida a un estímulo neutro
   aumenta el agrado. El metaanálisis de Bornstein (1989), con más de 200 experimentos, lo
   confirma. El efecto es mayor con estímulos complejos y con pocas exposiciones, y se debilita
   con estímulos simples y con exposiciones muy numerosas.
2. **Fluidez (B).** Según Reber, Schwarz y Winkielman (2004), lo que se procesa con facilidad se
   vive como placentero, y la facilidad se atribuye a la belleza del objeto. La repetición, la
   claridad figura–fondo y lo prototípico aumentan la fluidez.
3. **Efecto de predicción (B).** Huron (2006): el placer de acertar. En la familiaridad no gusta
   la exposición en sí, sino la predicción que cumple.
4. **La familiaridad activa la recompensa más que el gusto declarado (B).** Pereira et al. (2011),
   con fMRI: las áreas límbicas y de recompensa responden más a la música **familiar** que a la que
   el sujeto dice que le gusta.
5. **Aumentar la repetición mejora la música no repetitiva (B).** Margulis (2013) hizo oír
   fragmentos de 1 minuto de Berio y Carter, en el original o con segmentos repetidos
   literalmente. Las versiones con repetición se valoraron como **más agradables, más interesantes
   y más probablemente obra de un artista humano**. La repetición literal, añadida sin oficio, ya
   mejoró la valoración.
6. **La repetición «musicaliza» (B).** En la ilusión del habla convertida en canto (Deutsch,
   Henthorn y Lapidis 2011), una frase hablada, repetida varias veces, pasa a oírse cantada.
   Margulis extiende la idea: la repetición es lo que hace que un sonido se oiga como música.
7. **La repetición traslada la atención a escalas mayores (B).** En la detección de repeticiones
   a lo largo de varias exposiciones (Margulis 2012), al principio se detectan mejor las
   repeticiones cortas. Con más escuchas se detectan las largas, y se pierde parte de la precisión
   con las cortas. Lo mismo sugiere Pollard-Gott (1983) con los temas. **Repetir libera atención
   para la forma.** Es la condición para que el oyente perciba algo de la escala global.
8. **El gusto sube con la familiaridad, sea cual sea la complejidad (B).** En Madison y Schiölde
   (2017), 40 piezas de cuatro niveles de complejidad, escuchadas 28 veces cada una a lo largo de
   unas cuatro semanas, gustaron más cada vez, en todos los niveles. No apareció la U invertida.

### 4.3 Cuándo aburre la repetición

1. **Con escucha atenta, la curva es una U invertida (B).** Szpunar, Schellenberg y Pliner (2004):
   - con escucha incidental, el agrado crece con el número de exposiciones;
   - con escucha atenta, sube y luego baja.

   Schellenberg, Peretz y Vieillard (2008) lo repiten con hasta 32 exposiciones: lineal en la
   escucha incidental, U invertida en la atenta. Nuestro oyente escucha atento.
2. **La complejidad decide hacia dónde va la curva (B).** Heyduk (1975), con cuatro piezas de
   piano de complejidad graduada: con la exposición, las piezas más complejas que el óptimo de cada
   oyente subieron en agrado, y las más simples bajaron. Es la predicción de Berlyne: la
   familiaridad baja la complejidad *percibida*. Lo simple, repetido, cae por debajo del óptimo; lo
   rico, repetido, se acerca a él.
3. **La implicación neural cae con la repetición inmediata (B).** Madsen et al. (2019), con 60
   oyentes, EEG y música instrumental clásica: la correlación entre sujetos de la respuesta
   cerebral, una medida de implicación, **bajó con las repeticiones** de música en estilo
   familiar. La música en estilo poco familiar la sostuvo mejor, sobre todo en oyentes con
   formación.
4. **Gold et al. (2019) (B).** Siete repeticiones bajaron el agrado, pero no movieron el óptimo de
   sorpresa.
5. **Habituación frente a fluidez (C, teoría).** Huron (2013) propone que la forma musical
   gestiona dos fuerzas opuestas: la repetición da **fluidez** (agrado) y también **habituación**
   (pérdida de interés). La habituación se recupera con el tiempo y se «resetea» con algo nuevo.
   De ahí sale el patrón universal: presentar, repetir pronto, contrastar y volver. **El regreso,
   tras un contraste, es más placentero que la repetición seguida.** Meyer (1956) ya notaba algo
   parecido: tras varias repeticiones, el oyente pasa a esperar el cambio (la «saturación»).
6. **Nuestro propio oyente (C, un oyente).** Al Dvořák auténtico (op. 75 n.º 4) le dio un 2,
   «bastante repetitiva, parece siempre lo mismo». En el corpus, esa pieza tiene un 24,5 % de
   repetición literal (no extremo) y un **45,6 % de transporte**, el más alto de los Dvořák. Lo que
   cansó pudo ser la uniformidad de textura y de registro, no la cantidad de repetición.

### 4.4 Qué repetición gusta y cuál aburre

| Gusta [L/P] | Aburre [L/P] |
|---|---|
| Repetir el **primer plano** (la melodía, la célula) cambiando **alguna capa** del fondo: armonía, textura, registro o instrumento | Repetir **todas las capas** a la vez durante más de una frase: melodía, bajo, armonía y textura idénticos (defecto n.º 12 del inventario) |
| La repetición **inmediata a escala de idea** (2 + 2 compases de la oración; antecedente y consecuente) | La repetición inmediata a escala de **sección**: A A sin nada entre medias |
| El **regreso tras un contraste** (A B A'): la habituación se ha recuperado | El tercer eslabón idéntico de una secuencia; la coda que repite células sin liquidar (defecto n.º 15) |
| La repetición de material **rico** (armonía con color, ritmo con perfil) | La repetición de material **simple** (arpegio del acorde, figura de catálogo): cae por debajo del óptimo (Heyduk) |
| La repetición **temprana** (en los primeros 10–20 s) | Que el tema no vuelva hasta pasado mucho tiempo: no se fija |
| Repetición con **dirección**: cada vuelta lleva a otro sitio (otro registro, otra armonía, más intensidad) | El transporte mecánico de un patrón: cambia las notas y nada más (la Humoresque, con el 42 %) |

**Qué contradice.** Tres reglas nuestras van en contra de la evidencia y del repertorio:
- `enganche.md` §6 limita la repetición literal a menos del 20 %; el repertorio está entre el 24
  y el 35 %.
- `forma.md` §6 lleva por título «Regreso y variación: nunca literal».
- `anticliches.md` trata la repetición literal de una sección como cliché.

Lo que delata a un pastiche no es la repetición literal de la melodía (`autenticidad.md` ya lo
dice: «los auténticos repiten literalmente sin miedo»). Lo que lo delata es la **repetición de
todas las capas** y la **falta de contraste entre repeticiones**. Propuesta [P] para reescribir
esas reglas:
- la melodía puede volver literal, en el 20–35 % de sus notas;
- cuando vuelve, cambia al menos una capa (bajo, armonía, textura, registro o instrumento);
- dos apariciones seguidas de la misma sección solo van juntas si son de 8 compases o menos y la
  segunda cambia alguna capa.

### 4.5 La repetición, escala por escala

| Escala | Qué se repite | Cuánto, en el repertorio | Cómo se mide en nuestra partitura |
|---|---|---|---|
| Motivo (1–3 s) | La célula de 3–5 notas, con su ritmo | 33–55 % de las células de 4 notas reaparecen (corpus) [M] | `perfil_estilo` → `mel_reuso_motivo`; objetivo ≥ 30–35 % |
| Idea básica (2 compases) | La idea, repetida o en la dominante (oración) | Casi siempre en los temas de forma clásica (Caplin) [L] | ¿Los compases 3–4 de cada tema reproducen el ritmo de 1–2? (`partitura_texto.py`) |
| Frase y periodo (8 compases) | El antecedente reaparece como consecuente | Norma del periodo [L] | Similitud de los compases 1–2 y 5–6 de cada tema |
| Sección (30–60 s) | El tema entero vuelve tras un contraste | El 94 % de los pasajes vuelve (Ollen y Huron) [L] | % de la duración ocupada por material de A reconocible (melodía de ≥ 2 compases con el mismo ritmo y contorno) |
| Obra (minutos) | Los hitos: tema, gesto inicial, promesa, pico | Rima entre comienzo y final [P] | ¿Vuelve el gesto de los primeros 4 compases en los últimos 8? |
| Entre escuchas | La obra entera | La familiaridad sube el gusto (Madison y Schiölde) [L] | En los kits a ciegas, preguntar también tras una 2.ª escucha |

**Medida nueva propuesta [P]: la matriz de autosimilitud por capas.**
1. Se compara cada compás con todos los demás en tres capas por separado:
   - la melodía (intervalos y ritmo);
   - el bajo (alturas y ritmo);
   - la textura (figura del acompañamiento y número de voces).
2. La matriz de cada capa da tres datos:
   - (a) cuánto se repite, que es la masa fuera de la diagonal;
   - (b) a qué distancia se repite;
   - (c) si en cada regreso de la melodía cambia al menos una capa más.
3. El **índice de habituación** es el mayor tramo, en segundos, en que ninguna de las tres capas
   cambia de figura. Orientativo: ≤ 20–30 s, coherente con la renovación cada 15–30 s de
   `enganche.md` §2. La renovación se hace **variando una capa del material ya oído**, no
   inventando material nuevo.

---

## 5. Picos emocionales y escalofríos

### 5.1 Evidencia

| Estudio | Diseño | Qué rasgos aparecen en los momentos de pico |
|---|---|---|
| Sloboda 1991 | 83 oyentes recuerdan pasajes que les dieron respuestas físicas (retrospectivo) | **Lágrimas**: apoyaturas melódicas y secuencias. **Escalofríos**: armonía nueva o inesperada, cambios súbitos de dinámica o textura. **Corazón acelerado**: aceleración y síncopa |
| Panksepp 1995 | Escalofríos durante la escucha | Se agrupan en un ***crescendo*** (Pink Floyd); en otras piezas, muy dispersos |
| Guhn, Hamm y Zentner 2007 | Pasajes de 7–12 s propensos al escalofrío, con medidas fisiológicas | *Crescendo*; **ampliación del registro** (más agudo y más grave a la vez); armonía inesperada; **alternancia entre el solista y el acompañamiento**. Los escalofríos coinciden con picos de activación fisiológica |
| Grewe et al. 2007 | Escucha con registro continuo | Entrada de una voz o un instrumento nuevo, aumento de intensidad y brillo, comienzos de sección. La respuesta es **muy individual**: ningún rasgo la provoca de forma fiable |
| Salimpoor et al. 2011 | PET y fMRI | Dopamina en la anticipación (caudado) y en el pico (*accumbens*) |
| Bannister y Eerola 2018 | 24 oyentes propensos; se **quita** la sección de pico de tres piezas | Los escalofríos bajan en las tres piezas, pero poco (agregado: p = 0,049). Hay tramos de control con los mismos rasgos (cambio dinámico, entrada de un instrumento) que **no** los provocan. Los autores lo atribuyen al **contexto previo** |
| de Fleurian y Pearce 2021 | Revisión sistemática de 167 informes (1980–2020) | Se repiten los *crescendos*, los clímax, el aumento súbito de intensidad, la armonía inesperada, los cambios de textura o de tonalidad y la entrada de voces o instrumentos. Proponen tres mecanismos posibles. Solo leí el resumen y una fuente secundaria |
| Mori e Iwanaga 2017 | Escalofríos frente a lágrimas | Son dos picos distintos: el escalofrío va con activación y excitación; las lágrimas, con un estado más sereno y triste |

### 5.2 Implicaciones

- **Lo que hay en común (B).** El pico es una **expansión**: más intensidad, más registro (por los
  dos extremos), más voces y una armonía que no se esperaba, **tras un contexto que lo ha
  preparado**. El rasgo suelto no basta (Bannister y Eerola): la preparación es parte del pico.
- **Dos tipos de pico [L/P].**
  - El de **escalofrío**: expansión y sorpresa armónica, f–ff, registro en abanico.
  - El de **lágrima**: apoyatura y secuencia, sobre todo en *p*, en un regreso o en la coda.

  Una obra redonda puede tener uno de cada en sitios distintos: el clímax y la vuelta final del
  tema.
- **Qué corrige.**
  - `enganche.md` §4 define el clímax «registral agudo» como el tipo por defecto. Guhn et al.
    encontraron algo más concreto: el **abanico de registro**, el agudo y el grave a la vez. En un
    dúo se consigue con la cuerda en el agudo y el bajo del piano en su octava más grave, en el
    mismo compás. Es un clímax «agudo» que no suena a fórmula, porque el grave cambia de color.
  - La alternancia entre el solista y el acompañamiento (Guhn) apoya darle al piano la melodía en
    algún tramo (perfil del usuario) y hacer que el solista «responda».
  - Las apoyaturas sirven para las lágrimas, **pero** ya ponemos el doble que el repertorio
    (`huella-del-metodo.md`: 4,2–6,1 por 8 compases, frente a 2,0–2,8). Repartidas por todas
    partes pierden su efecto, porque dejan de contrastar con el fondo (§2.3). Hay que
    **concentrarlas** en 2–3 sitios.
- **Advertencia.** La respuesta es individual (Grewe), los datos de Sloboda son retrospectivos y la
  manipulación de Bannister y Eerola dio efectos pequeños. Son probabilidades, no recetas.

### 5.3 Cómo medirlo [P]

Por compás, con `partitura_texto.py` y los eventos:
- la dinámica escrita;
- el **ámbito total** (la nota más grave de todas las partes y la más aguda);
- la densidad (ataques por pulso);
- el número de voces;
- la distancia armónica del acorde a la tónica (con `cifrados.py` y el plan).

En el compás del clímax deben coincidir:
1. el ámbito total máximo de la obra, o casi (≥ percentil 95 de sus compases);
2. la dinámica máxima;
3. una **novedad armónica**: el primer acorde o la primera tonalidad de ese tipo en toda la obra;
4. una subida sostenida previa de ≥ 15 s (§2.2).

`analisis_global.py` ya comprueba la cima reservada. El abanico de registro y la novedad armónica
serían la ampliación natural.

---

## 6. Tensión: lo que dicen GTTM y *Tonal Pitch Space*

### 6.1 Evidencia

- **GTTM** (Lerdahl y Jackendoff 1983): cuatro estructuras (agrupación, métrica, reducción de
  intervalos de tiempo y reducción prolongacional). Sus reglas de agrupación se han confirmado
  bien:
  - Deliège (1987): las fronteras se oyen donde hay un silencio, una nota larga o un cambio de
    registro, de dinámica, de articulación o de timbre;
  - Frankland y Cohen (2004) cuantificaron esas reglas en melodías.
- **Tensión prolongacional.** *Tonal Pitch Space* (Lerdahl 2001) da a cada acorde una tensión.
  Esa tensión se suma a partir de su distancia armónica respecto al acorde del que depende, la
  disonancia de superficie y la tensión heredada en el árbol. Lerdahl y Krumhansl (2007) muestran
  que el modelo predice bien las valoraciones de tensión.
- **Pero lo local manda.**
  - Bigand y Parncutt (1999): la tensión de las secuencias largas depende sobre todo de las
    cadencias cercanas.
  - Farbood (2012), con un modelo paramétrico: la tensión que se oye en tiempo real es una suma
    ponderada de la intensidad, la altura, el tempo, la densidad de ataques y la tensión armónica,
    y **la intensidad y el tempo pesan mucho**.
  - Granot y Eitan (2011): los parámetros dinámicos interactúan, y no siempre suman.
- **Meyer (1989) y Hopkins (1990)** distinguen dos clases de clímax:
  - el **sintáctico**, construido con la armonía, la melodía y el ritmo, que exige conocer el
    estilo;
  - el **«estadístico»**, construido con los parámetros secundarios (intensidad, registro,
    densidad, tempo), que cualquier oyente procesa.

  También el cierre puede hacerse «por agotamiento» de los secundarios.
- **Lerdahl (1992), «Cognitive constraints on compositional systems».** Un sistema compositivo
  solo se percibe si su superficie permite inferir la jerarquía. La estructura profunda tiene que
  **asomar** en la superficie: por la repetición, por cadencias claras y por fronteras marcadas.

### 6.2 Implicaciones

- La curva de tensión del plan (0–10 por sección) acierta en la forma, pero conviene planificarla
  **por frase** (de cadencia a cadencia, ventanas de 10–20 s). El oyente integra en esa escala.
- El arco global que se percibe es el de los **parámetros secundarios**. Un oyente no músico
  sigue la dinámica, el registro y la densidad sin esfuerzo, mientras que la tensión armónica
  profunda la sigue mal. Por eso **el arco global se escribe con los secundarios** y la armonía
  da color y tensión **local**.
- Lo profundo debe asomar (Lerdahl 1992): si la estructura de fondo importa, que se oiga en
  cadencias claras, fronteras marcadas y temas que vuelven.

### 6.3 Medida propuesta [P]: curva de tensión observada

Por compás:
- T = z(dinámica) + z(altura media de la melodía) + z(ataques por pulso) + z(número de voces) +
  z(distancia TPS simplificada del acorde a la tónica local), con el acorde tomado del cifrado del
  plan;
- se suaviza con una ventana de 4 compases;
- se compara con `[tension]` del plan: correlación y posición del máximo.

Comprobaciones:
- el máximo observado debe caer en el compás de `[climax]`;
- la curva debe subir **por oleadas**: al menos 2 máximos locales previos, cada uno más alto que el
  anterior;
- tras el clímax, la bajada debe ser más rápida que la subida.

Son los criterios de `enganche.md` §4, ahora calculados sobre la partitura y no solo declarados en
el plan.

---

## 7. Segmentación y enlaces: el corazón concatenacionista

- **Evidencia.**
  - Deliège (1987) y Clarke y Krumhansl (1990) (B): las fronteras se oyen donde coinciden varios
    cambios de superficie.
  - Sridharan et al. (2007), con fMRI (B): las transiciones entre movimientos activan las redes de
    atención. La frontera es un acontecimiento en sí, que pide atención.
  - Lalitte y Bigand (2006) (B): el oyente detecta los enlaces incoherentes, tenga formación o no.
  - Granot y Jacoby (2011) (B): los indicios de superficie y la semejanza temática guían el orden
    que el oyente reconstruye.
- **Implicaciones.**
  - **Una frontera de sección clara** cambia 2–3 parámetros a la vez (por ejemplo, la textura y la
    dinámica, más la tonalidad). Con menos, no se oye la nueva sección. Con 5 o más a la vez, el
    oyente pierde el hilo (`forma.md` §5 ya lo pide; aquí tiene apoyo empírico).
  - **Un hilo que cruza**: algo que sigue igual a través de la frontera, como una nota común, la
    figura del acompañamiento, la célula o el instrumento. Es lo que hace que el oyente entienda
    el enlace.
  - **La frontera se anuncia**: en los 2–4 compases anteriores, algo la prepara (una retención,
    un *ritardando*, la dominante de lo que viene, la célula del tema siguiente). Es lo que el
    usuario echa en falta cuando dice que no entiende un cambio.
- **Medida [P].** Para cada frontera del plan, contar los parámetros que cambian entre los 2
  compases de antes y los 2 de después:
  - registro medio de la melodía (≥ 5 semitonos);
  - dinámica (≥ 1 grado);
  - figura del acompañamiento;
  - tonalidad;
  - tempo;
  - valor rítmico dominante de la melodía;
  - instrumento que lleva la melodía.

  Objetivo:
  - de 2 a 4 cambios en las fronteras de sección, y al menos 1 parámetro sin cambiar (el hilo);
  - de 0 a 1 cambio en las fronteras internas de frase.

  Avisar con 5 o más cambios, o con 0 en una frontera de sección.

---

## 8. El cierre y la sensación de obra acabada

### 8.1 Evidencia

- **Cierre melódico y tonal (B).**
  - Boltz (1989): las melodías que terminan en la tónica se juzgan más completas.
  - Rosner y Narmour (1992), con pares de acordes: los factores armónicos de manual (el grado,
    la posición de la soprano, el estado fundamental) explicaron **sorprendentemente poco** del
    cierre percibido. Un acorde suelto no cierra; cierra el contexto que lo rodea, y de ahí salen
    los puntos 2–4 de §8.2.
  - Sears, Caplin y McAdams (2014): el cierre percibido va de mayor a menor en este orden:
    cadencia perfecta, imperfecta, semicadencia. Sears et al. (2018): la nota y el acorde finales
    son de lo más previsible de la obra.
- **Cierre por los parámetros secundarios (C, teoría con apoyo indirecto).** Hopkins (1990), sobre
  Mahler: una obra puede cerrar «por agotamiento» aunque la sintaxis no cierre. Basta con que la
  intensidad baje, el registro se asiente, el tempo frene y la textura se aclare.
- **El *ritardando* final (B).** Sundberg y Verrillo (1980) estudiaron su forma. Friberg y Sundberg
  (1999) mostraron que los *ritardandi* finales que gustan siguen la curva de frenado de un
  corredor que se para.
- **Los gestos de apertura y cierre se reconocen fuera de contexto (B).** Granot y Jacoby
  (2011–2012): es de lo poco global que el oyente percibe con seguridad.
- **El final pesa en el recuerdo (B).** Rozin et al. (2004): el pico es lo que más predice el
  recuerdo afectivo, y la duración apenas cuenta. Schäfer, Zimmermann y Sedlmeier (2014) estudian
  lo mismo en experiencias musicales vividas.
- **Nuestro oyente (C).** «Parece que no supo terminar» (En vela, que acaba en la 5.ª); prefiere
  un cierre que se oiga como cierre.

### 8.2 Qué hace que una obra parezca acabada [L/P]

Lo que suma, de más a menos importante:
1. **Cierre sintáctico máximo**: CAP con 2̂–1̂ o 7̂–1̂ en la melodía y la tónica en la parte fuerte
   de un hipercompás fuerte. Es la única cadencia de la obra con los 5 factores de Narmour.
2. **Confirmación**: tras la CAP, una o dos cadencias de refuerzo, una plagal o un pedal de
   tónica. El oyente necesita tiempo para «creer» el final; un acorde suelto no basta.
3. **Agotamiento de los secundarios**:
   - o bien diminuendo, registro que se asienta y textura que se aclara;
   - o bien, en un final brillante, la acumulación seguida de un corte limpio.

   En los dos casos, el *ritardando* escrito al final, o una *stretta* que acelera y frena de
   golpe.
4. **Rima con el comienzo**: el gesto inicial, o la célula, vuelve en los últimos compases,
   transformado. Hace de hito de memoria (§1) y de «marco».
5. **La identidad, por última vez**: la promesa resuelta o el tema liquidado (`enganche.md` §5).
6. **Proporción**: la coda no debe ser ni un apéndice de dos acordes ni otra sección. La evidencia
   aquí es débil; guiarse por los modelos de `repertorio/`.

### 8.3 Duración y recuerdo

- La **desatención a la duración** (Rozin et al. 2004) quiere decir que alargar no compra
  recuerdo. Una sección de más diluye el pico y retrasa el final.
- El usuario ya lo dijo: 2:10 bien, 2:55 «algo larga».
- **Regla.** Antes de añadir una sección, se añade una **aparición** más del tema (con otra capa
  cambiada) o se refuerza el final.

### 8.4 Medida [P]

Un índice de cierre de los últimos 8 compases, que suma un punto por cada uno de estos rasgos:
- CAP con 1̂ en la melodía en un tiempo fuerte;
- al menos una cadencia o un pedal de confirmación;
- dinámica final ≤ *p* o ≥ *f* con un corte limpio;
- *rit.*, *allargando* o calderón escritos;
- el gesto inicial reaparece (similitud de ritmo y contorno con los compases 1–4);
- la nota más grave del bajo, en la tónica.

Objetivo: ≥ 5 de 6. Comprobar también que ninguna cadencia anterior de la obra tiene un índice de
cierre igual o mayor que la final: si lo tiene, la obra «se acaba» antes de tiempo.

---

## 9. Preferencia y complejidad: dónde estamos en la U

- **Evidencia.**
  - Berlyne (1971) propuso la U invertida. Chmiel y Schubert (2017) revisaron 57 estudios y en 50
    encontraron una U invertida, entera o en tramos; con criterios más estrictos, otros cuentan
    menos.
  - Gold et al. (2019) y Cheung et al. (2019): ya resumidos en `expectativa-melodica.md` §3.
  - North y Hargreaves (1995): el agrado por la música pop sigue una U invertida con la complejidad
    subjetiva, y la familiaridad lo modula.
  - Heyduk (1975) y Madison y Schiölde (2017): la familiaridad desplaza la curva, y lo complejo
    gana con las escuchas.
- **Diagnóstico [P].** El usuario dice a la vez «simplonas» (los temas del cuaderno) y «siempre lo
  mismo» (algunas obras). No es contradictorio:
  - nuestros temas son **simples en el material**: arpegio, 3.as (el doble que el repertorio) y
    fórmulas de catálogo;
  - y **cambiantes en la superficie**: secuencias, células nuevas en cada compás, transporte.

  Es la peor combinación posible. Lo simple no gana con la repetición (Heyduk), y lo que cambia
  sin repetirse no deja que nada se fije. El repertorio hace lo contrario: **material rico** (un
  acorde con color, un ritmo con perfil, una disonancia que se trata bien) **repetido muchas
  veces**, con el fondo cambiando.
- **Regla.** Invertir la estrategia: menos ideas, más ricas, y repetidas más. La riqueza va en la
  idea (`ejes-de-riqueza.md`: armonía, frase y textura) y la variedad en las capas que la rodean.
- **Medida.** Por un lado, el reuso de células (`mel_reuso_motivo` ≥ 30–35 %) y el transporte
  (`mel_secuencia` ≤ 30 %). Por otro, la riqueza armónica del tema (acordes distintos de la
  tónica, la dominante y la subdominante, y dominantes secundarias en los 8 primeros compases),
  con `cifrados.py` sobre el plan. Si sube el reuso y la riqueza no baja, vamos en la dirección
  buena.

---

## 10. Fluidez de procesamiento y lo prototípico

- **Evidencia (B).**
  - Reber, Schwarz y Winkielman (2004): la simetría, el contraste figura–fondo, la claridad, lo
    prototípico y la exposición previa aumentan la fluidez y el agrado.
  - Van Balen et al. (2015, ya en `expectativa-melodica.md`): en el audio, la prominencia de la
    melodía fue el mejor predictor del enganche.
  - Ward, Goodman e Irwin (2014): los consumidores eligen lo familiar aunque digan buscar
    novedad.
- **Implicaciones.**
  - **La melodía, siempre en primer plano**: registro separado del acompañamiento, el piano sin
    doblarla ni cubrirla (avisos de `analisis_oficio.py`).
  - **Un molde de frase prototípico** (oración, periodo) como base del tema principal. La
    irregularidad (`forma.md` §7) va en la continuación, la transición o el desarrollo, **no en la
    presentación** del tema. La primera vez que suena, el tema tiene que ser lo más fácil de
    procesar de toda la obra.
- **Medida [P].** En los primeros 8 compases del tema principal:
  - ¿los compases 3–4 repiten el ritmo de los compases 1–2? (oración o periodo);
  - ¿la melodía está a ≥ 5 semitonos por encima de la voz más aguda del acompañamiento en ≥ 80 %
    de los pulsos? (esto ya es casi el aviso de «piano que tapa»).

---

## 11. La memorabilidad de la obra, no solo del tema

- **Evidencia.**
  - `memorabilidad-temas.md` [M]: ningún rasgo melódico separa los temas célebres de los
    controles, con 46 temas.
  - En la literatura, los efectos de los rasgos son pequeños (Jakubowski et al. 2017: 62,5 % de
    aciertos), mientras que **la exposición** es lo que más pesa en el *earworm* (Halpern y
    Bartlett 2011; Byron y Fowles 2013: seis escuchas dan más *earworms* que dos).
  - Dentro de una obra, **cada aparición del tema es una exposición**.
- **Regla.** La memorabilidad de una obra breve se compra sobre todo con el **número de apariciones
  reconocibles** del tema y de su célula, y con su espaciado. Los rasgos finos de la melodía
  cuentan menos.
- **Objetivo [P] para 2–3 minutos.**
  - El tema entero, o su antecedente reconocible, al menos 3 veces.
  - La célula de cabeza, al menos 8–12 veces, contando las que suenan dentro de B, la transición y
    la coda.
  - La primera repetición del tema, antes del 25 % de la duración.
- **Medida [P].** Buscar en la melodía de todas las partes (no solo en la del solista) la célula
  de cabeza: el patrón de ritmo y contorno de los compases 1–2 del tema, con transporte admitido.
  Contar sus apariciones y su posición en segundos. `memorabilidad.py` y `perfil_estilo.py` ya
  tienen *m-types* y patrones; falta la búsqueda por obra entera, en todas las voces.

---

## 12. Reglas de composición derivadas de la ciencia

Ordenadas por la solidez de la evidencia. Cada una lleva su medida. Los umbrales son [P]
salvo que se indique otra cosa.

1. **Repetir más el primer plano (A).** La melodía tiene entre el 20 y el 35 % de sus notas en
   repeticiones literales, y ≥ 30–35 % de las células de 4 notas reaparecen. El transporte no pasa
   del 30 %.
   - Evidencia: mera exposición (Bornstein 1989), Margulis 2013, Ollen y Huron 2004 y nuestro
     corpus.
   - Medida: `perfil_estilo.py` → `mel_repeticion`, `mel_reuso_motivo` y `mel_secuencia`.
   - Sustituye el «< 20 %» de `enganche.md` §6.
2. **En cada regreso, la melodía reconocible y al menos una capa distinta (B).** La capa puede ser
   el bajo, la armonía, la textura, el registro o el instrumento. Nunca más de una frase con las
   cuatro capas idénticas.
   - Evidencia: habituación (Szpunar 2004, Madsen 2019, Huron 2013) y la escucha del Dvořák op. 75
     n.º 4.
   - Medida: matriz de autosimilitud por capas (§4.5) y `[regreso]` de `analisis_oficio.py`.
   - Sustituye el «nunca literal» de `forma.md` §6.
3. **Repetir pronto (B).** La idea básica se repite en los primeros 10–20 s. El tema vuelve entero
   antes del 25 % de la obra y aparece ≥ 3 veces en total. La célula de cabeza, ≥ 8 veces.
   - Evidencia: Ollen y Huron 2004, Huron 2006 (rasgos distintivos pronto) y la exposición en el
     *earworm*.
   - Medida: búsqueda de la célula en la obra entera (§11).
4. **Repetición inmediata, solo a escala de idea; a escala de sección, siempre con un contraste
   entre medias (B).** Las fórmulas válidas son A–B–A', estribillo–episodio–estribillo y
   antecedente–consecuente; A–A seguidas, no. Tres eslabones idénticos, tampoco.
   - Evidencia: Huron 2013 y la U de la escucha atenta (Szpunar 2004; Schellenberg 2008).
   - Medida: la distancia entre repeticiones de la matriz de autosimilitud.
5. **Material rico, pocas ideas (B).** Si una idea va a repetirse mucho, debe tener riqueza propia:
   un acorde con color, un ritmo con perfil, una disonancia bien tratada. Lo simple (el arpegio del
   acorde, la fórmula) se usa poco y de paso.
   - Evidencia: Heyduk 1975, Madison y Schiölde 2017, Bornstein 1989 y la escucha del cuaderno
     («simplonas»).
   - Medida: % de 3.as en la melodía ≤ 20 % (`huella-del-metodo.md`) y riqueza armónica del tema
     (§9).
6. **El arco global se escribe con los parámetros secundarios (B).** Dinámica, registro, densidad y
   número de voces suben por oleadas hacia el clímax y bajan más deprisa. La armonía da tensión
   **local**, de cadencia a cadencia.
   - Evidencia: Bigand y Parncutt 1999, Farbood 2012, Meyer 1989 y Lerdahl y Krumhansl 2007.
   - Medida: la curva de tensión observada (§6.3) frente a `[tension]` del plan; el máximo en
     `[climax]`.
7. **El clímax es una expansión preparada (B).** Coinciden:
   - el abanico de registro, que es el ámbito total máximo de la obra;
   - la dinámica máxima;
   - una novedad armónica (la primera aparición de ese acorde o esa tonalidad);
   - si se puede, la entrada o el relevo de una voz.

   Lo precede una subida de ≥ 15 s.
   - Evidencia: Guhn et al. 2007, Grewe et al. 2007, Sloboda 1991, de Fleurian y Pearce 2021,
     Salimpoor et al. 2011 y Bannister y Eerola 2018.
   - Medida: §5.3.
8. **Cada frontera de sección cambia 2–4 parámetros, conserva un hilo y se anuncia (B).** Nunca 5
   o más cambios de golpe, ni una frontera sin preparar en los 2–4 compases previos.
   - Evidencia: Lalitte y Bigand 2006, Deliège 1987, Clarke y Krumhansl 1990 y las escuchas de H6
     («cambios que no entendí»).
   - Medida: recuento por frontera (§7).
9. **No confiar en lo que el oído no retiene (A–B).** El regreso a la tonalidad principal tras más
   de 20 s fuera de ella tiene que anunciarse con el tema y con una retransición sobre la
   dominante. La tonalidad sola no hace de «vuelta a casa». Los planes tonales lejanos y las
   proporciones exactas son andamio, no experiencia.
   - Evidencia: Cook 1987, Marvin y Brinkman 1999, Farbood 2016, Karno y Konečni 1992, Eitan y
     Granot 2008 y Tillmann y Bigand 1996.
   - Medida: segundos fuera de la tónica antes de cada regreso, y si el regreso coincide con el
     tema.
10. **El final suma todos los cierres (B).** Lleva una CAP con 1̂ en un tiempo fuerte, una
    confirmación, el agotamiento de los secundarios o el corte limpio tras la acumulación, el
    *rit.* escrito y una rima con el comienzo. Ninguna cadencia anterior cierra tanto como la
    última.
    - Evidencia: Boltz 1989, Sears et al. 2014, Narmour 1990, Friberg y Sundberg 1999, Granot y
      Jacoby 2011 y el oyente («no supo terminar»).
    - Medida: índice de cierre (§8.4).
11. **La sorpresa necesita su pauta (B).** Cada sorpresa del plan tiene antes, en la misma obra,
    al menos 2 versiones «normales» del mismo lugar. Las apoyaturas y las disonancias expresivas
    se concentran en 2–3 sitios, no en cada compás.
    - Evidencia: Gold et al. 2019, Cheung et al. 2019, Huron 2006 y nuestra huella (el doble de
      apoyaturas que el repertorio).
    - Medida: §2.3 y apoyaturas por 8 compases ≤ 2,5 fuera de los puntos marcados.
12. **El tema, la primera vez, es lo más fácil de procesar de la obra (B).** Va en primer plano y
    en un molde prototípico (oración o periodo). La irregularidad de frase va después.
    - Evidencia: Reber et al. 2004, Van Balen et al. 2015 y Huron 2006.
    - Medida: §10.
13. **La obra enseña antes de sorprender (B).** Los primeros 20–30 s presentan y repiten la célula,
    el giro firma y la textura base. La segunda mitad se predice mejor que la primera.
    - Evidencia: Huron 2006 (expectativa dinámica), Pearce 2018 y Meyer 1956.
    - Medida: la ganancia del STM por mitades (§2.1).
14. **Más apariciones antes que más secciones (C–B).** Alargar no compra recuerdo: el pico y el
    final pesan más que la duración. Antes de añadir material nuevo, se añade una aparición
    variada del tema o se refuerza el final. El objetivo es de 2 a 2:30 min.
    - Evidencia: Rozin et al. 2004 y el perfil del usuario.
    - Medida: duración y número de apariciones del tema.
15. **Dos picos distintos: escalofrío y lágrima (C).** El clímax es una expansión f–ff (regla 7).
    Otro momento, en *p*, junta la apoyatura, la secuencia y el regreso del tema (en A' o en la
    coda).
    - Evidencia: Sloboda 1991 y Mori e Iwanaga 2017.
    - Medida: marcar los dos en el plan y comprobar con §5.3 que no coinciden.

**Lo que no se puede delegar.** La respuesta del pico es individual (Grewe), la U depende del
oyente (Berlyne, Heyduk) y nuestro corpus es de tiempos lentos. El juez sigue siendo la escucha
del usuario. Las reglas 1–4 y 9 se pueden contrastar con un kit:
- la misma obra en dos versiones, con más y con menos repetición del tema y el mismo número de
  compases;
- la misma obra con dos secciones intercambiadas (§3.3).

---

## 13. Fuentes

**Expectativa y teoría**
- Huron, D. (2006). *Sweet Anticipation: Music and the Psychology of Expectation*. MIT Press.
  https://mitpress.mit.edu/9780262582780/sweet-anticipation/
- Huron, D. (2013). A psychological approach to musical form: The habituation–fluency theory of
  repetition. *Current Musicology*, 96, 7–35. https://doi.org/10.7916/cm.v0i96.5312
- Meyer, L. B. (1956). *Emotion and Meaning in Music*. University of Chicago Press.
  https://press.uchicago.edu/ucp/books/book/chicago/E/bo3643616.html
- Meyer, L. B. (1989). *Style and Music: Theory, History, and Ideology*. University of Pennsylvania
  Press.
- Hopkins, R. G. (1990). *Closure and Mahler's Music: The Role of Secondary Parameters*. University
  of Pennsylvania Press.
- Narmour, E. (1990). *The Analysis and Cognition of Basic Melodic Structures: The
  Implication-Realization Model*. University of Chicago Press.
- Schellenberg, E. G. (1997). Simplifying the implication-realization model of melodic
  expectancy. *Music Perception*, 14(3), 295–318. https://doi.org/10.2307/40285723
- Pearce, M. T. (2018). Statistical learning and probabilistic prediction in music cognition.
  *Annals of the New York Academy of Sciences*, 1423, 378–395.
  https://pmc.ncbi.nlm.nih.gov/articles/PMC6849749/
- Snyder, B. (2000). *Music and Memory: An Introduction*. MIT Press.
  https://mitpress.mit.edu/9780262692373/music-and-memory/

**Forma global y concatenacionismo**
- Levinson, J. (1997). *Music in the Moment*. Cornell University Press.
  https://www.cornellpress.cornell.edu/book/9780801471322/music-in-the-moment/
- Kivy, P. (2001). Music in memory and music in the moment. En *New Essays on Musical
  Understanding*. Oxford University Press.
- Cook, N. (1987). The perception of large-scale tonal closure. *Music Perception*, 5(2), 197–205.
  https://doi.org/10.2307/40285392
- Marvin, E. W. y Brinkman, A. (1999). The effect of modulation and formal manipulation on
  perception of tonic closure by expert listeners. *Music Perception*, 16(4), 389–407.
  https://doi.org/10.2307/40285801
- Farbood, M. M. (2016). Memory of a tonal center after modulation. *Music Perception*, 34(1),
  71–93. https://doi.org/10.1525/mp.2016.34.1.71
- Karno, M. y Konečni, V. J. (1992). The effects of structural interventions in the first movement
  of Mozart's Symphony in G minor K. 550 on aesthetic preference. *Music Perception*, 10(1), 63–72.
  https://doi.org/10.2307/40285538
- Gotlieb, H. y Konečni, V. J. (1985). The effects of instrumentation, playing style, and structure
  in the Goldberg Variations by Johann Sebastian Bach. *Music Perception*, 3(1), 87–102.
  https://doi.org/10.2307/40285323
- Tillmann, B. y Bigand, E. (1996). Does formal musical structure affect perception of musical
  expressiveness? *Psychology of Music*, 24(1), 3–17. https://doi.org/10.1177/0305735696241002
- Tillmann, B. y Bigand, E. (2004). The relative importance of local and global structures in music
  perception. *Journal of Aesthetics and Art Criticism*, 62(2), 211–222.
  https://doi.org/10.1111/j.1540-594X.2004.00153.x
- Lalitte, P. y Bigand, E. (2006). Music in the moment? Revisiting the effect of large scale
  structures. *Perceptual and Motor Skills*, 103(3), 811–828.
  https://doi.org/10.2466/pms.103.3.811-828
- Granot, R. Y. y Jacoby, N. (2011). Musically puzzling I: Sensitivity to overall structure in the
  sonata form? *Musicae Scientiae*, 15(3), 365–386. https://doi.org/10.1177/1029864911409508
- Granot, R. Y. y Jacoby, N. (2012). Musically puzzling II: Sensitivity to overall structure in a
  Haydn E-minor sonata by musicians and non-musicians. *Musicae Scientiae*, 16(1), 67–80.
  https://doi.org/10.1177/1029864911423146
- Eitan, Z. y Granot, R. Y. (2008). Growing oranges on Mozart's apple tree: «Inner form» and
  aesthetic judgment. *Music Perception*, 25(5), 397–418. https://doi.org/10.1525/mp.2008.25.5.397
- Tan, S.-L., Spackman, M. P. y Peaslee, C. L. (2006). The effects of repeated exposure on liking
  and judgments of musical unity of intact and patchwork compositions. *Music Perception*, 23(5),
  407–421. https://doi.org/10.1525/mp.2006.23.5.407
- Pollard-Gott, L. (1983). Emergence of thematic concepts in repeated listening to music.
  *Cognitive Psychology*, 15(1), 66–94. https://doi.org/10.1016/0010-0285(83)90004-X
- Deliège, I., Mélen, M., Stammers, D. y Cross, I. (1996). Musical schemata in real-time listening
  to a piece of music. *Music Perception*, 14(2), 117–160. https://doi.org/10.2307/40285715

**Segmentación, tensión y GTTM**
- Lerdahl, F. y Jackendoff, R. (1983). *A Generative Theory of Tonal Music*. MIT Press.
  https://mitpress.mit.edu/9780262621076/a-generative-theory-of-tonal-music/
- Lerdahl, F. (2001). *Tonal Pitch Space*. Oxford University Press.
  https://doi.org/10.1093/acprof:oso/9780195178296.001.0001
- Lerdahl, F. (1992). Cognitive constraints on compositional systems. *Contemporary Music Review*,
  6(2), 97–121. https://doi.org/10.1080/07494469200640161
- Lerdahl, F. y Krumhansl, C. L. (2007). Modeling tonal tension. *Music Perception*, 24(4), 329–366.
  https://doi.org/10.1525/mp.2007.24.4.329
- Bigand, E. y Parncutt, R. (1999). Perceiving musical tension in long chord sequences.
  *Psychological Research*, 62(4), 237–254. https://doi.org/10.1007/s004260050053
- Farbood, M. M. (2012). A parametric, temporal model of musical tension. *Music Perception*, 29(4),
  387–428. https://doi.org/10.1525/mp.2012.29.4.387
- Granot, R. Y. y Eitan, Z. (2011). Musical tension and the interaction of dynamic auditory
  parameters. *Music Perception*, 28(3), 219–246. https://doi.org/10.1525/mp.2011.28.3.219
- Krumhansl, C. L. (1996). A perceptual analysis of Mozart's Piano Sonata K. 282: Segmentation,
  tension, and musical ideas. *Music Perception*, 13(3), 401–432. https://doi.org/10.2307/40286177
- Clarke, E. F. y Krumhansl, C. L. (1990). Perceiving musical time. *Music Perception*, 7(3),
  213–251. https://doi.org/10.2307/40285462
- Deliège, I. (1987). Grouping conditions in listening to music: An approach to Lerdahl &
  Jackendoff's grouping preference rules. *Music Perception*, 4(4), 325–359.
  https://doi.org/10.2307/40285378
- Frankland, B. W. y Cohen, A. J. (2004). Parsing of melody: Quantification and testing of the local
  grouping rules of Lerdahl and Jackendoff's *A Generative Theory of Tonal Music*. *Music
  Perception*, 21(4), 499–543. https://doi.org/10.1525/mp.2004.21.4.499
- Sridharan, D., Levitin, D. J., Chafe, C. H., Berger, J. y Menon, V. (2007). Neural dynamics of
  event segmentation in music. *Neuron*, 55(3), 521–532. https://doi.org/10.1016/j.neuron.2007.07.003

**Cierre**
- Boltz, M. (1989). Perceiving the end: Effects of tonal relationships on melodic completion.
  *Journal of Experimental Psychology: Human Perception and Performance*, 15(4), 749–761.
  https://doi.org/10.1037/0096-1523.15.4.749
- Rosner, B. S. y Narmour, E. (1992). Harmonic closure: Music theory and perception. *Music
  Perception*, 9(4), 383–411. https://doi.org/10.2307/40285561
- Sears, D., Caplin, W. E. y McAdams, S. (2014). Perceiving the classical cadence. *Music
  Perception*, 31(5), 397–417. https://doi.org/10.1525/mp.2014.31.5.397
- Sears, D. R. W., Pearce, M. T., Caplin, W. E. y McAdams, S. (2018). Simulating melodic and
  harmonic expectations for tonal cadences using probabilistic models. *Journal of New Music
  Research*, 47(1), 29–52. https://doi.org/10.1080/09298215.2017.1367010
- Sundberg, J. y Verrillo, V. (1980). On the anatomy of the retard: A study of timing in music.
  *Journal of the Acoustical Society of America*, 68(3), 772–779. https://doi.org/10.1121/1.384816
- Friberg, A. y Sundberg, J. (1999). Does music performance allude to locomotion? A model of final
  ritardandi derived from measurements of stopping runners. *Journal of the Acoustical Society of
  America*, 105(3), 1469–1484. https://doi.org/10.1121/1.426687
- Rozin, A., Rozin, P. y Goldberg, E. (2004). The feeling of music past: How listeners remember
  musical affect. *Music Perception*, 22(1), 15–39. https://doi.org/10.1525/mp.2004.22.1.15
- Schäfer, T., Zimmermann, D. y Sedlmeier, P. (2014). How we remember the emotional intensity of
  past musical experiences. *Frontiers in Psychology*, 5, 911. https://doi.org/10.3389/fpsyg.2014.00911

**Repetición, exposición y fluidez**
- Margulis, E. H. (2014). *On Repeat: How Music Plays the Mind*. Oxford University Press.
  https://doi.org/10.1093/acprof:oso/9780199990825.001.0001
- Albrecht, J. (2014). Reseña de *On Repeat*. *Music Theory Online*, 20(4).
  https://mtosmt.org/issues/mto.14.20.4/mto.14.20.4.albrecht.php
- Margulis, E. H. (2013). Aesthetic responses to repetition in unfamiliar music. *Empirical
  Studies of the Arts*, 31(1), 45–57. https://doi.org/10.2190/EM.31.1.c
- Margulis, E. H. (2012). Musical repetition detection across multiple exposures. *Music
  Perception*, 29(4), 377–385. https://doi.org/10.1525/mp.2012.29.4.377
- Ollen, J. y Huron, D. (2004). Listener preferences and early repetition in musical form. Actas de
  la 8.ª ICMPC (no consultado; citado por Margulis 2014 y Albrecht 2014).
- Deutsch, D., Henthorn, T. y Lapidis, R. (2011). Illusory transformation from speech to song.
  *Journal of the Acoustical Society of America*, 129(4), 2245–2252. https://doi.org/10.1121/1.3562174
- Ockelford, A. (2005). *Repetition in Music: Theoretical and Metatheoretical Perspectives*.
  Ashgate.
- Zajonc, R. B. (1968). Attitudinal effects of mere exposure. *Journal of Personality and Social
  Psychology*, 9(2, Pt. 2), 1–27. https://doi.org/10.1037/h0025848
- Bornstein, R. F. (1989). Exposure and affect: Overview and meta-analysis of research, 1968–1987.
  *Psychological Bulletin*, 106(2), 265–289. https://doi.org/10.1037/0033-2909.106.2.265
- Reber, R., Schwarz, N. y Winkielman, P. (2004). Processing fluency and aesthetic pleasure.
  *Personality and Social Psychology Review*, 8(4), 364–382.
  https://doi.org/10.1207/s15327957pspr0804_3
- Szpunar, K. K., Schellenberg, E. G. y Pliner, P. (2004). Liking and memory for musical stimuli as
  a function of exposure. *Journal of Experimental Psychology: Learning, Memory, and Cognition*,
  30(2), 370–381. https://doi.org/10.1037/0278-7393.30.2.370
- Schellenberg, E. G., Peretz, I. y Vieillard, S. (2008). Liking for happy- and sad-sounding music:
  Effects of exposure. *Cognition and Emotion*, 22(2), 218–237.
  https://doi.org/10.1080/02699930701350753
- Heyduk, R. G. (1975). Rated preference for musical compositions as it relates to complexity and
  exposure frequency. *Perception & Psychophysics*, 17(1), 84–90. https://doi.org/10.3758/BF03204003
- Madison, G. y Schiölde, G. (2017). Repeated listening increases the liking for music regardless
  of its complexity. *Frontiers in Neuroscience*, 11, 147. https://doi.org/10.3389/fnins.2017.00147
- Madsen, J., Margulis, E. H., Simchy-Gross, R. y Parra, L. C. (2019). Music synchronizes
  brainwaves across listeners with strong effects of repetition, familiarity and training.
  *Scientific Reports*, 9, 3576. https://doi.org/10.1038/s41598-019-40254-w
- Pereira, C. S., Teixeira, J., Figueiredo, P., Xavier, J., Castro, S. L. y Brattico, E. (2011).
  Music and emotions in the brain: Familiarity matters. *PLoS ONE*, 6(11), e27241.
  https://doi.org/10.1371/journal.pone.0027241
- Nunes, J. C., Ordanini, A. y Valsesia, F. (2015). The power of repetition: Repetitive lyrics in a
  song increase processing fluency and drive market success. *Journal of Consumer Psychology*,
  25(2), 187–199. https://doi.org/10.1016/j.jcps.2014.12.004
- Ward, M. K., Goodman, J. K. e Irwin, J. R. (2014). The same old song: The power of familiarity in
  music choice. *Marketing Letters*, 25(1), 1–11. https://doi.org/10.1007/s11002-013-9238-1

**Picos emocionales**
- Sloboda, J. A. (1991). Music structure and emotional response: Some empirical findings.
  *Psychology of Music*, 19(2), 110–120. https://doi.org/10.1177/0305735691192002
- Panksepp, J. (1995). The emotional sources of «chills» induced by music. *Music Perception*,
  13(2), 171–207. https://doi.org/10.2307/40285693
- Blood, A. J. y Zatorre, R. J. (2001). Intensely pleasurable responses to music correlate with
  activity in brain regions implicated in reward and emotion. *PNAS*, 98(20), 11818–11823.
  https://doi.org/10.1073/pnas.191355898
- Grewe, O., Nagel, F., Kopiez, R. y Altenmüller, E. (2007). Listening to music as a re-creative
  process: Physiological, psychological, and psychoacoustical correlates of chills and strong
  emotions. *Music Perception*, 24(3), 297–314. https://doi.org/10.1525/mp.2007.24.3.297
- Guhn, M., Hamm, A. y Zentner, M. (2007). Physiological and musico-acoustic correlates of the
  chill response. *Music Perception*, 24(5), 473–484. https://doi.org/10.1525/mp.2007.24.5.473
- Salimpoor, V. N., Benovoy, M., Larcher, K., Dagher, A. y Zatorre, R. J. (2011). Anatomically
  distinct dopamine release during anticipation and experience of peak emotion to music. *Nature
  Neuroscience*, 14(2), 257–262. https://doi.org/10.1038/nn.2726
- Bannister, S. y Eerola, T. (2018). Suppressing the chills: Effects of musical manipulation on the
  chills response. *Frontiers in Psychology*, 9, 2046. https://doi.org/10.3389/fpsyg.2018.02046
- de Fleurian, R. y Pearce, M. T. (2021). Chills in music: A systematic review. *Psychological
  Bulletin*, 147(9), 890–920. https://doi.org/10.1037/bul0000341
- Mori, K. e Iwanaga, M. (2017). Two types of peak emotional responses to music: The
  psychophysiology of chills and tears. *Scientific Reports*, 7, 46063. https://doi.org/10.1038/srep46063

**Preferencia y complejidad**
- Berlyne, D. E. (1971). *Aesthetics and Psychobiology*. Appleton-Century-Crofts.
- Chmiel, A. y Schubert, E. (2017). Back to the inverted-U for music preference: A review of the
  literature. *Psychology of Music*, 45(6), 886–909. https://doi.org/10.1177/0305735617697507
- North, A. C. y Hargreaves, D. J. (1995). Subjective complexity, familiarity, and liking for
  popular music. *Psychomusicology*, 14(1–2), 77–93. https://doi.org/10.1037/h0094090
- Gold, B. P., Pearce, M. T., Mas-Herrero, E., Dagher, A. y Zatorre, R. J. (2019). Predictability
  and uncertainty in the pleasure of music: A reward for learning? *Journal of Neuroscience*,
  39(47), 9397–9409. https://doi.org/10.1523/JNEUROSCI.0428-19.2019
- Cheung, V. K. M., Harrison, P. M. C., Meyer, L., Pearce, M. T., Haynes, J.-D. y Koelsch, S.
  (2019). Uncertainty and surprise jointly predict musical pleasure and amygdala, hippocampus, and
  auditory cortex activity. *Current Biology*, 29(23), 4084–4092.
  https://doi.org/10.1016/j.cub.2019.09.067

**Del propio repositorio**
- `docs/investigacion/huella-del-metodo.md` (repetición y apoyaturas: nosotros frente al corpus).
- `docs/investigacion/memorabilidad-temas.md` (ningún rasgo melódico separa los temas célebres).
- `docs/investigacion/calibracion-h9.md` (el regreso literal de Dvořák, en el 20 % de la op. 75 n.º 1).
- `memoria/perfil-gusto.md` (las escuchas del usuario).
- Medidas de §4.1: `python herramientas/perfil_estilo.py medir obras/<carpeta>/<obra>.ly --plan
  obras/<carpeta>/plan.toml`, y `repertorio/perfiles/*.json` (14-12-2026).
