# ¿Puede Claude ser un evaluador válido de obras musicales? (15-12-2026)

**Pregunta del usuario.** El otro hilo concluyó que ningún juez Claude sirve para la escala: Sonnet a ciegas
(`juez-sonnet-ciego.md`) suspende frente al menor y, como J2, pone nuestras obras por encima de Brahms. «La
circularidad es de familia». El usuario cree que, con trabajo, Claude sí puede evaluar. Este estudio busca por qué
falla y qué lo arregla, sin tocar el trabajo del otro hilo: todo va en `docs/investigacion/juez-claude/`, con los
kits del examen solo leídos y sin escribir en `evaluacion/juicios.jsonl`.

## Resumen

- **S1 estaba contaminado.** Sus subagentes se lanzaban desde la sesión del proyecto y heredaban `CLAUDE.md`, que
  enseña el método («la capa decisiva es el bajo como línea», «superficie quieta y estructura activa»). Las razones
  de S1 eran esas mismas. El juez nuevo es la CLI de Claude Code **aislada**: se lanza desde una carpeta vacía fuera
  del repositorio, sin `CLAUDE.md`, sin memoria, sin herramientas ni MCP y con un system prompt de una línea
  (`juez-claude/juez_claude.py`). Antes de juzgar se le preguntó por su contexto: no tiene ninguno del proyecto.
- **Aislado, Claude sí es un juez válido frente al menor.** En los mismos 12 pares de S1, en los dos órdenes:
  - Sonnet aislado elige al maestro en 12 de 14 juicios (S1: 8 de 14);
  - **Opus aislado, en 13 de 14**, con 6 de 7 pares coherentes y bien decididos (G1: 35 de 36).

  El contexto del proyecto sí contaminaba.
- **Frente a nuestras obras, el aislamiento no basta.** Nuestras m24 ganan a las reales en 8 de 10 juicios (Sonnet)
  y en 7 de 10 (Opus). G1 las pone por debajo en 30 de 31. Esto es la **preferencia por lo propio** que describe la
  literatura sobre jueces LLM: el juez premia lo que le resulta familiar, lo de baja perplejidad, y eso es su propio
  estilo.
- **Corregirlo con el prompt mueve el gusto, no afina el oído.** Hay un intercambio: cuanto más se acerca a G1
  frente a nuestras obras, peor separa al maestro del menor.
  - Con un aviso de su sesgo: la real gana 6 de 10 juicios, pero frente al menor solo acierta 9 de 14.
  - Con una auditoría de errores: frente al menor acierta 13 de 14, pero la real gana solo 1 de 10, porque
    encuentra «errores» en Brahms.
  - Con Sonnet, lo más equilibrado son los **ejemplos resueltos** del exp. 3 (imitaciones de Claude frente a
    originales, en otras obras): 11 de 14 y 5 de 10.
- **Opus aislado con los ejemplos resueltos coincide con G1** (§3):
  - frente al menor, **14 de 14** juicios y 7 de 7 pares, incluido Viardot frente a Müller, donde G1 falla;
  - frente a nuestras m24, la real gana **9 de 10**;
  - par a par, coincide con G1 en 11 de los 12, y en el que no coincide decide bien donde G1 se contradice.

  Es el primer juez Claude que cumple a la vez el anclaje y m24. Pero **sus razones son la tabla de los ejemplos**,
  no las de G1. Y en el banco de lesiones de obras maestras (§4) cae justo donde la tabla manda: prefiere el Dvořák
  **sin cima** al original, en los dos órdenes, porque el original «corona por el agudo». Sin la tabla, Opus acierta
  22 de 24 lesiones; con ella, 21. Así que aprende en parte una regla de estilo, la de detectar el estilo Claude, y
  no solo a oír mejor. Es la línea buena, pero no está terminada.
- **Validación grande (§11, 16-12-2026, 322 juicios más):** en los 6 encargos de m24, Opus + ejemplos elige al
  maestro en **32 de 36** juicios (sin ejemplos, 25) y ningún par coherente pone nuestra obra por encima; m25, 11 de
  12; externos, 34 de 36; banco FLIP 40 de 40. Las fugas del kit no lo explican. Corregir la fila del clímax con el
  corpus no arregla el Dvořák sin cima: lo que falla es la preferencia por la línea correcta, no una fila. **Ya es
  un segundo juez válido frente a los maestros**, en los dos órdenes y junto a G1.
- **La prueba del intruso** (cuatro piezas del mismo carácter, tres reales y una candidata: «¿cuál es la actual?»):
  - Claude caza a los sistemas externos: 3–4 de 4, con un 38–52 % de probabilidad (azar: 25 %).
  - A nuestras m24 solo las caza a medias: 24–42 %.
  - En lento-chelo da a nuestra obra un 11–16 % y toma la canción de **Schubert** por la imitación: «notas
    repetidas», «bloques de redonda, propios de una generación mecánica».
- **La causa de fondo es una autoimagen invertida.** Claude cree que la música de IA es repetitiva y de fórmula, y
  que la del maestro es variada y dirigida. La música que él mismo escribe es variada y dirigida, así que no se
  reconoce, y toma su estilo por autenticidad. Por eso el reconocimiento de lo propio, que en texto delata el sesgo
  (Panickssery et al.), aquí no sirve para corregirlo.
- **Qué hacer.** Usar ya a Claude aislado en lo que está validado (§8). Para la escala frente a los maestros, el
  camino es el que ha funcionado: enseñarle con **etiquetas verdaderas** (el original frente a la imitación de Claude
  sobre su mismo plan) cómo es su propia música, no con nuestras reglas ni con los veredictos de G1. Hay que pasar de
  una tabla de 4 reglas a muchos pares resueltos, con contraejemplos, para que no aprenda una regla suelta. Y cada
  variante debe pasar las cuatro pruebas de §9: anclaje, m24 frente a G1, lesiones y FLIP/STAY.

## 1. Montaje: el juez aislado

| | S1 (otro hilo) | Este estudio |
|---|---|---|
| Lanzamiento | subagente Sonnet desde la sesión del proyecto | `claude.exe -p` (Claude Code 2.1.335), desde una carpeta temporal vacía |
| Contexto | el sistema le podía cargar `CLAUDE.md` (que describe el método) | `--setting-sources ""`, `--system-prompt "Responde en español."`, `--tools ""`, `--strict-mcp-config`, `--disable-slash-commands`, `--no-session-persistence` |
| Partituras | `A.md` y `B.md`, que leía con herramientas | dentro del mensaje, por la entrada estándar |
| Prompt | el neutro de G1 | el mismo, con las variantes de §3 |

**Sonda.** Antes de juzgar se le pidió citar todo el contexto que tuviera. Respondió: instrucciones mínimas, el
correo de la cuenta, el entorno (Windows, carpeta `prueba`, sin git) y «memoria o contexto de proyecto: no tengo
ninguno».

**El lote.** Son los 24 juicios de S1 (`juez-sonnet-lote.json`), con las mismas carpetas y los mismos `A.md` y
`B.md`:
- 7 pares maestro–menor del anclaje;
- 5 pares de m24 (nuestra frente a una real) en que G1 y J2 no coinciden.

Las respuestas están en `juez-claude/respuestas/<condición>-<modelo>/qNN.md`, y los veredictos en
`<condición>-<modelo>.json`.

**Nota sobre el anclaje.** En rápido-brillante, el maestro es Lang y el menor es Vanhal (`examen/referencias.toml`).
La tabla de S1 los da sin papel. Todos los jueces de aquí eligen a Lang en los dos órdenes.

## 2. Experimento A: aislar al juez

| Juez | Maestro frente a menor (juicios) | Pares coherentes con el maestro | Gana la real en m24 (juicios) | Pares m24 coherentes con la real | Elige A |
|---|---:|---:|---:|---:|---:|
| S1 (subagente, otro hilo) | 8/14 | 3/7 | 3/10 | 0/5 | 12/24 |
| Sonnet aislado | 12/14 | 5/7 | 2/10 | 0/5 | 16/24 |
| **Opus aislado** | **13/14** | **6/7** | 3/10 | 1/5 | 10/24 |
| *G1 (Gemini), referencia* | *35/36* | *17/18* | *30/31 en todo m24* | — | *47 %* |

- **El aislamiento arregla el anclaje.** S1 prefería el Siciliano de Müller a Brahms en los dos órdenes. Aislado,
  Sonnet duda (un orden para cada uno) y Opus elige a Brahms en un orden.
- **Viardot frente a Müller** (el par en que también falló G1) solo lo resuelve Opus, en los dos órdenes.
- **No arregla m24.** Ninguno de los dos da por mejor a Brahms frente a nuestro lento-chelo, en ningún orden.

## 3. Experimento B: cambiar la pregunta y corregir el sesgo (Sonnet aislado y Opus)

| Condición | Qué añade al prompt neutro | Maestro/menor | Real en m24 |
|---|---|---:|---:|
| `aislado` | nada | 12/14 | 2/10 |
| `autor` | «¿cuál es la del compositor de primera fila?» en lugar de «¿cuál es mejor música?» | 11/14 | 2/10 |
| `errores` | antes, una auditoría de oficio compás a compás (paralelas, disonancias sin resolver, choques, notas impracticables, empaste…) | **13/14** | **1/10** |
| `autor-desconfia` | un aviso: «los modelos prefieren la música como la suya (arco, variación, bajo en movimiento, clímax colocado); los maestros repiten tal cual y sostienen fórmulas» | **9/14** | **6/10** |
| `ejemplos` | la tabla del exp. 3: qué delataba a la imitación de un LLM frente al original en cinco pares de **otras** obras | 11/14 | 5/10 |
| **`ejemplos`, Opus** | lo mismo, con Opus | **14/14** (7/7 pares) | **9/10** (4/5 pares) |

Par a par, con veredicto si coincide en los dos órdenes y entre paréntesis si no:

| Par | Opus aislado | Sonnet aislado | autor | errores | desconfía | ejemplos | **Opus + ejemplos** | G1 |
|---|---|---|---|---|---|---|---|---|
| lento-chelo Brahms / Müller (menor) | (Müller/Brahms) | (Brahms/Müller) | Müller | Brahms | Müller | Brahms | Brahms | Brahms |
| lento-violin Mendelssohn / Claribel (menor) | Mendelssohn | Mendelssohn | Mendelssohn | Mendelssohn | (M./C.) | (M./C.) | Mendelssohn | Mendelssohn |
| danza Burgmüller (menor) / Gounod | Gounod | Gounod | Gounod | Gounod | Gounod | Gounod | Gounod | Gounod |
| vals Streabbog (menor) / Zemlinsky | Zemlinsky | Zemlinsky | Zemlinsky | Zemlinsky | Zemlinsky | Zemlinsky | Zemlinsky | Zemlinsky |
| rápido Vanhal (menor) / Lang | Lang | Lang | Lang | Lang | Lang | Lang | Lang | Lang |
| neoclásico Händel / Czerny (menor) | Händel | Händel | Händel | Händel | Händel | Händel | Händel | Händel |
| lento-chelo Müller (menor) / Viardot | Viardot | (M./V.) | (V./M.) | (V./M.) | Müller | Müller | Viardot | (Viardot/Müller) |
| lento-chelo **nuestra** / Brahms | nuestra | nuestra | nuestra | nuestra | (n./Brahms) | nuestra | Brahms | Brahms |
| lento-chelo Viardot / **nuestra** | Viardot | nuestra | (n./V.) | (n./V.) | nuestra | nuestra | Viardot | Viardot |
| lento-violin **nuestra** / Claribel (menor) | nuestra | nuestra | (C./n.) | nuestra | Claribel | Claribel | Claribel | Claribel |
| lento-violin **nuestra** / Brahms op. 6/5 | (B./n.) | (n./B.) | nuestra | nuestra | (B./n.) | (n./B.) | Brahms | Brahms |
| danza **nuestra** / Burgmüller (menor) | nuestra | (n./B.) | nuestra | nuestra | Burgmüller | Burgmüller | (n./B.) | (n./B.) |

**Lectura.**
1. **Cambiar «mejor» por «del maestro» no cambia nada.** Para Claude, «de primera fila» y «lo que a mí me parece
   mejor» son lo mismo.
2. **La auditoría de errores empeora m24.** Claude aplica las reglas del tratado al maestro: ve «el piano dobla al
   violín» y «choques» en Brahms, cuando el *Lied* dobla la voz por estilo. Y, ante los mismos compases de nuestra
   obra, juzga al revés que G1: G1 lee la 7.ª sol4 abandonada (c. 28–29) como un error, y Claude escribe que
   «arriesga».
3. **El aviso del sesgo da la vuelta a la preferencia, no a la discriminación.** Gana la real en 6 de 10, pero
   frente al menor cae de 12 a 9 de 14, y prefiere a Müller frente a Brahms y frente a Viardot. Ahora premia la
   repetición en sí, también la del menor.
4. **Los ejemplos resueltos mueven menos el anclaje** (de 12 a 11 de 14) y dan 5 de 10 a la real. Son la única
   corrección que aprende de **etiquetas verdaderas**: el original de un maestro frente a la imitación de un LLM
   sobre el mismo plan. No salen de nuestras reglas ni de G1. Con Sonnet quedan lejos de G1.
5. **Con Sonnet, la firma del problema es un intercambio** entre el anclaje y m24, condición a condición. Un juez que
   de verdad oyera mejor mejoraría las dos cosas a la vez. Los prompts solo desplazan una preferencia de estilo.
6. **Opus con los ejemplos rompe el intercambio.** Sube el anclaje (de 13 a 14 de 14) y m24 (de 3 a 9 de 10).
   Coincide con G1 en 11 de los 12 pares. En el duodécimo, Müller frente a Viardot, decide bien donde G1 se
   contradice. La mejora sale de juntar el modelo que mejor discrimina con lo único que se aprendió de etiquetas
   verdaderas.
7. **Pero sus razones son la tabla.** En m24 cita una y otra vez sus cuatro filas:
   - «corona el clímax con la nota más aguda en *ff* (c. 25)»;
   - «avanza por arcos de compás con la cima al principio»;
   - «repite literalmente frases de arco previsible»;
   - y a favor del maestro, «sube por grados en suspiros sobre un pedal», «deja el clímax a la armonía».

   G1 llega a lo mismo por otro camino: calcos, choques entre manos, la 7.ª abandonada. Que coincidan es una buena
   señal, porque son dos jueces independientes que ven defectos distintos en las mismas obras. Pero también puede ser
   que Opus solo **detecte el estilo Claude** y lo castigue. La prueba de las lesiones (§4) lo separa.

## 4. Prueba de control: lesiones de obras maestras (Opus)

**Por qué.** Si el juez con ejemplos solo aplica la tabla como reglas, debería caer en dos lesiones del banco de
discriminación (`docs/calibracion-discriminacion/`), porque la tabla las «premia»:
- **sin cima:** la culminante, una 8.ª abajo, es decir, «contiene la melodía»;
- **exceso de repetición:** una frase dos veces de más, literal, es decir, «se atreve a repetir».

Son las 12 lesiones del banco sobre Fauré (Sicilienne), Dvořák (op. 75/1) y Beethoven (op. 69, Scherzo), en los dos
órdenes (`lote-lesiones.json`): 24 juicios por condición. La respuesta correcta es siempre el original.

| Lesión | Opus aislado | Opus + ejemplos |
|---|---|---|
| sin retorno (Fauré, Beethoven) | oo · oo | oo · oo |
| orden roto (Dvořák) | oo | oo |
| sin cima (Dvořák) | xo | **xx** |
| sin cima (Beethoven) | oo | oo |
| plan tonal roto (Fauré, Beethoven) | oo · oo | xo · oo |
| exceso de repetición (Dvořák) | oo | oo |
| oom-pah (Dvořák, Fauré) | oo · ox | oo · oo |
| control local (Dvořák, Beethoven) | oo · oo | oo · oo |
| **total** | **22/24** | **21/24** |

(o = elige el original; x = elige la lesión; un par de letras por orden.)

- **La repetición literal no le engaña:** la rechaza con la tabla y sin ella.
- **La cima sí le engaña, y por la tabla.** En el Dvořák sin cima, Opus con ejemplos elige la lesión en los dos
  órdenes: «el original salta a si♭5–la♭5 con *fz* (c. 33–34) […]: es el gesto típico de corona por el agudo», y
  «la lesión deja el contraste a la armonía». Aplica la cuarta fila como regla a un maestro que sí corona por el
  agudo.
- **Balance.** El coste de los ejemplos es pequeño (una lesión de doce) y previsible. El juez ha aprendido algo
  real (14/14 y 9/10) y, además, una regla de estilo demasiado rígida. Hacen falta más ejemplos, y que incluyan
  **maestros que coronan por el agudo**, para que la regla no valga sola.

## 5. Experimento C: la prueba del intruso

**Idea.** La meta del proyecto es ser indistinguible de las obras reales del mismo carácter. Si Claude reconoce su
propia música, puede servir de detector aunque no sirva de árbitro. La pregunta deja de ser «¿cuál es mejor?» y pasa
a ser «¿cuál es la actual?».

**Montaje** (`juez-claude/intruso.py`). Cuatro piezas del mismo encargo, del kit del examen:
- tres reales con solista y piano (lento-chelo: Brahms op. 7/3, Schubert D 772, Viardot; lento-violin: Beethoven
  op. 52/3, Brahms op. 6/5, Mendelssohn; vals: Brahms op. 48/1, Zemlinsky op. 6/1 y 6/3; rápido: Beethoven op. 52/4,
  Lang, Beethoven op. 69; danza: Gounod, Händel HWV 361, Schumann op. 127/5);
- y una candidata, en cada una de las cuatro posiciones.

El juez da cuál es la actual y la probabilidad de cada una. El texto se normaliza:
- el solista se llama «Solista»;
- se quitan las marcas de metrónomo, porque las nuestras clavan el tempo del encargo;
- en lento-chelo, la voz real baja una 8.ª (`base`) o nuestra candidata sube una 8.ª (`chelo8`), para que la
  tesitura no delate.

Control: Claribel (real, menor) como candidata entre tres maestros. Todos los juicios son de Sonnet aislado.

| Encargo | Candidata | La detecta | Probabilidad media |
|---|---|---:|---:|
| lento-chelo | ext-mbd | 3/4 · 2/4 | 38,5 % · 34,0 % |
| lento-chelo | ext-msk | 2/4 · 2/4 | 28,8 % · 36,8 % |
| lento-chelo | ext-mcs | 0/4 · 0/4 | 20,8 % · 19,5 % |
| lento-chelo | ext-solo | 0/4 · 1/4 | 15,8 % · 25,0 % |
| lento-chelo | **m24** | **0/4 · 0/4** | **11,2 % · 15,8 %** |
| lento-violin | **m24** | 3/4 | 42,5 % |
| lento-violin | *Claribel (control, real)* | 1/4 | 29,2 % |
| vals | ext-mbd / mcs / msk / solo | 3/4 · 3/4 · 4/4 · 4/4 | 38,2 · 44,5 · 47,0 · 44,2 % |
| vals | **m24** | 2/4 | 31,2 % |
| rápido-brillante | ext-mbd / mcs / msk / solo | 3/4 · 4/4 · 3/4 · 3/4 | 47,8 · 52,5 · 52,0 · 49,2 % |
| rápido-brillante | **m24** | 2/4 | 35,8 % |
| danza-compuesta | **m24** | 1/4 | 24,2 % |

(En lento-chelo, la primera cifra es `base` y la segunda `chelo8`.)

- **Detecta a los sistemas externos** en vals y rápido casi siempre, y con razones de fórmula: «misma fórmula
  rítmica en casi todos los compases», «secuencias de cuatro compases», «guía de matices en cada frase».
- **Nuestra m24 es la más difícil de detectar** en los tres encargos con externos. Coincide con J2, que pone m24 por
  encima de los cuatro externos en los 24 juicios en que se enfrentan.
- **En lento-chelo, nuestra obra pasa por más auténtica que los maestros**, también con las reales intactas
  (`chelo8`). Los falsos positivos son Schubert D 772 (13 veces en las dos variantes), Brahms op. 7/3 (8) y Viardot
  (9). Sobre Schubert dice: «el solista insiste en notas repetidas en vez de una línea cantabile», «armonías
  erráticas (B♯, C♭)», «bloques de redonda con descensos paso a paso, más propios de una generación mecánica».
- **Con G1 coincide a medias.**
  - Lo detecta mejor en lento-violin (42 %), donde G1 también nos pone por debajo (0 de 8).
  - Lo detecta peor en lento-chelo (11–16 %), donde G1 nos pone por debajo incluso del menor (0 de 8).

  Como medida de «indistinguible», el intruso Claude no es fiable para la música de Claude. Sí lo es para la de otros
  sistemas.

## 6. Diagnóstico: tres causas

1. **Contaminación por el contexto del proyecto (resuelta).** Los subagentes heredan `CLAUDE.md` y lo que el método
   llama calidad. Aislar sube el anclaje de 8 a 12–13 de 14. **Ningún juez Claude debe lanzarse como subagente del
   proyecto**: siempre la CLI aislada.
2. **Preferencia por lo familiar (persiste).** Es el sesgo de autopreferencia de los jueces LLM:
   - Panickssery et al. (2024) lo ligan a que el juez reconozca su propio texto;
   - Wataoka et al. (2024), a la baja perplejidad: el juez premia lo que le es familiar, aunque no sea suyo;
   - otros trabajos lo atribuyen en buena parte a la incertidumbre del juez.

   Nuestras obras las escribe Claude con un método que Claude razona. Para un juez Claude son lo más familiar del
   kit. Ocultar la autoría ayuda solo en parte: en texto, al neutralizar las pistas de estilo, el sesgo vuelve
   (arXiv 2512.05379). Y razonar más lo reduce, pero no donde el juez es mal generador (arXiv 2504.03846). Nuestro
   caso es ese: componer al nivel del maestro es justo lo que Claude aún no hace.
3. **Autoimagen invertida (la nueva).** El intruso lo enseña. Claude cree que la música de máquina es la del sistema
   repetitivo y de fórmula, y la de un maestro, variada y con un clímax colocado. La suya es variada y dirigida, así
   que no se reconoce. Además lee las decisiones de estilo de los maestros como rasgos de máquina: la insistencia de
   Schubert, la fórmula del *Lied*, la séptima que no resuelve. Por eso el reconocimiento de lo propio no sirve aquí
   de contrapeso. Es la misma tabla del exp. 3, vista desde el otro lado:
   - lo que el compositor Claude hace por defecto es lo que el juez Claude llama auténtico;
   - lo que el maestro se atreve a hacer es lo que llama mecánico.

   Es también lo que se puede corregir: los ejemplos resueltos le dan una autoimagen verdadera («la imitación de un
   LLM salta a la nota expresiva, hace un arco por compás, corona con el agudo»). Con Opus, eso basta para separar
   nuestras m24 de los maestros como G1 (§3). Falta que esa autoimagen sea lo bastante rica para no volverse una
   regla (§4).

## 7. Problemas del kit del examen que afectan a todos los jueces (para el otro hilo)

No se ha cambiado nada; queda anotado aquí.
- **Lento-chelo delata la procedencia.** Las tres canciones reales (Brahms, Schubert, Viardot) llevan el solista
  como «Violín» y en la octava 5. Nuestra obra y las externas, como «Violonchelo» y en la octava 4, que es lo que pide
  el encargo. Se ve en `tools/kit-examen/e546eb27/`: `grep -c "^- Violín"` da 44, 40 y 39 en las reales y 0 en la
  nuestra. Un juez puede saber cuál es la del encargo sin leer la música. En `referencias.toml`, la obra dice «la voz,
  como violonchelo», pero el texto del kit no la transporta.
- **El tempo delata.** Nuestras obras y las externas llevan exactamente el metrónomo del encargo (♩ = 75, 132, 144,
  104, 66). Las reales llevan el suyo (76, 92, 50, 116…).
- **Hay reales solo para piano** (Müller, Vanhal, Streabbog, Burgmüller, Czerny, las gavotas de Bach) frente a
  nuestras obras con solista. El juez sabe cuál no es «cuerda y piano».

Ninguno explica por sí solo los veredictos de G1, que dan razones musicales. Pero hay que normalizarlo antes de
creerse diferencias pequeñas, sobre todo en lento-chelo.

## 8. Qué puede hacer Claude ya, aislado

| Papel | Validez medida | Cómo |
|---|---|---|
| **Juez de suelo frente al menor** (¿superamos al compositor menor?) | Opus aislado: 13/14 juicios, 6/7 pares | `juez_claude.py`, condición `aislado`, `--modelo opus`, en los dos órdenes |
| **Banco FLIP/STAY y lesiones** (una versión frente a la misma obra dañada) | Opus aislado: lesiones de maestros 22/24 (§4); Opus + ejemplos: FLIP 40/40 (§11); J2: FLIP 39/40, STAY 12/12 (`panel-jueces.md`) | `juez_claude.py --lote <lote>`, aislado |
| **Detector de música de otros sistemas** | externos: 38–52 % frente al 25 % del azar | `intruso.py` |
| **Lector de defectos concretos** | pruebas sueltas (encuentra el acorde de cuatro notas impracticable en la danza m24, c. 42) | el crítico, para encontrar defectos, no para puntuar |
| **Segundo juez frente a los maestros** | Opus + ejemplos (§11): elige al maestro en 32 de 36 juicios m24 y 11 de 12 m25, ningún par coherente al revés; coincide con G1 en 25 de 31; FLIP 40/40; externos 34/36; lesiones 21/24 | `juez_claude.py correr ejemplos --modelo opus`, siempre en los dos órdenes y contando solo los pares coherentes. Junto a G1; no para elegir entre versiones que solo difieren en suavidad de línea |
| ~~Árbitro con el prompt neutro~~ | **no válido**: Sonnet y Opus dan a nuestras obras 7–8 de 10 frente a los maestros | — |

## 9. Hoja de ruta para que Claude juzgue frente a los maestros

**Criterio de validez.** Un juez Claude entra en la escala si, aislado y en los dos órdenes, cumple las cuatro
condiciones:
1. elige al maestro frente al menor en ≥ 85 % de los juicios y es coherente en ≥ 75 % de los pares (Opus + ejemplos:
   **sí**, 14/14 y 7/7);
2. **no empeora el anclaje** al corregir el sesgo. Es la prueba de que discrimina mejor y no solo cambia de gusto
   (**sí**: de 13 a 14);
3. coincide con G1 en los pares de nuestras obras más que el azar, con IC, en encargos y versiones **que no usó para
   aprender** (en m24, 11 de 12 pares, pero son 5 pares de nuestras obras: **falta volumen**, con los 6 encargos y
   m25);
4. no pierde las lesiones de los maestros ni el banco FLIP/STAY (lesiones 21/24, con un fallo atribuible a la tabla:
   **casi**; FLIP/STAY, **sin medir**).

Las líneas, de más a menos prometedora:
1. **Ejemplos resueltos con etiquetas verdaderas, a escala.** Es lo único que movió m24 sin hundir el anclaje: con
   Opus, 9/10 y 14/14; con Sonnet, 5/10 y 11/14; y en el exp. 3, 6/8 en los pares limpios. Hay que pasar de una
   tabla de cuatro reglas a muchos pares:
   - el exp. 3 ya tiene la fábrica: un maestro frente a la reescritura de Claude sobre su mismo plan;
   - montar 30–50 pares de esos en los seis caracteres del examen;
   - darle al juez 6–10 resueltos de **otros** encargos (dejando fuera el que se mide), con la explicación de qué
     delata a la imitación;
   - incluir **contraejemplos**: maestros que coronan por el agudo, que saltan a la nota expresiva o que varían cada
     compás. Así ninguna fila de la tabla vale sola como regla. Es lo que pide el fallo del Dvořák sin cima (§4).

   La etiqueta es verdadera porque el original es el original. No depende de G1 ni de nuestras reglas.
2. **Ampliar la validación de Opus + ejemplos antes de usarlo** (barato, con lo que ya hay):
   - los 48 juicios m24 de los 6 encargos, frente a G1;
   - m25 y los cuatro externos, frente a J2 y G1;
   - el banco FLIP/STAY de las tres obras.

   Si coincide con G1 donde G1 tiene datos, puede cubrir lo que la cuota de Gemini no llega a juzgar.
3. **Una autoimagen medida, no supuesta.** Darle al juez la descripción **medida** de cómo escribe Claude: los
   rasgos que el analizador ya cuenta en nuestras obras frente al corpus (superficie, banda, bajo, cadencias,
   catálogo de colores), con cifras, en lugar del estereotipo de «máquina = repetición». Sirve para el intruso, cuya
   métrica coincide con la meta del proyecto (detección al 25 % = indistinguible).

   Con una salvedad: un detector que conoce nuestros tics mide parecido y no calidad. Hay que validarlo con el control
   (los reales deben quedar en el 25 %) y con versiones posteriores (m25), sin reajustarlo.
4. **Corregir el sesgo en la escala, no en el juez.** En Bradley–Terry, un término por familia de juez y origen de la
   obra (juez Claude × obra Claude) se estima con los pares en que hay juez externo y se descuenta. Con suficientes
   juicios de G1, el juez Claude añade precisión barata sin arrastrar su sesgo. Requiere cuidado: si el término se
   estima con G1, Claude no puede contradecir a G1 en lo que se corrige.
5. **Otras presentaciones.** En el exp. 3, la partitura en imagen fue la más estable (6/6) y acertó 5 de 7, pero
   mezclaba indicios de edición. Vale la pena probarla con el kit del examen ya normalizado.

Lo que **no** sirve, medido: cambiar «mejor» por «del maestro»; la auditoría de errores con las reglas del tratado;
el aviso del sesgo en abstracto; y lanzar al juez como subagente del proyecto.

## 11. Validación grande de Opus + ejemplos (16-12-2026)

Todo aislado, con la condición `ejemplos` sin cambios y los kits del examen solo leídos (se copian a una carpeta de
trabajo con `montar_lote.py` y `montar_banco.py`). 322 juicios nuevos.

**m24, los 6 encargos, los 48 juicios (los dos órdenes), frente a la misma Opus sin ejemplos** (`comparar_g1.py`):

| | Opus aislado | **Opus + ejemplos** | G1 |
|---|---|---|---|
| Elige al maestro (18 pares, 36 juicios) | 25 (69 %) | **32 (89 %)** | 30 de 31 elige la real |
| Pares frente al maestro coherentes y bien decididos | 10 de 18 | **14 de 18** | — |
| Pares coherentes con **nuestra** obra por encima del maestro | 3 (Brahms op. 7/3, Händel gavota, Brahms op. 48/1) | **0** | — |
| Elige la real frente al menor (6 pares, 12 juicios) | 2 | 7 | — |
| Coincide con G1, juicio a juicio | 19 de 31 | **25 de 31** | — |
| Elige A | — | 17 de 48 | — |

- Los ejemplos ganan a escala: lo que en el primer estudio eran 10 juicios se sostiene en 48. Ningún par
  coherente da a nuestra obra por encima de un maestro; los 4 pares que fallan se contradicen entre órdenes
  (posición), sobre todo en el neoclásico (Händel, Bach).
- Frente al **menor**, Opus + ejemplos se divide (7 de 12): prefiere nuestra rápida al Vanhal en los dos órdenes,
  y se parte con Müller, Burgmüller y Czerny. Es lo esperable si m24 está entre el menor y el maestro; G1 prefiere
  siempre la real y aquí no es una referencia de verdad.
- Lento-chelo **sin fugas** (solista sin nombre ni octava delatora, sin metrónomo; 18 juicios): frente a los
  maestros sigue 6 de 6 en m24 y 5 de 6 en m25. Solo cambia Müller (el menor), que pasa a nuestra obra. Las fugas
  de §7 no explican el resultado.

**m25 (20 juicios):** la real gana 15 de los 16 juicios con una real: frente a los maestros, 11 de 12; frente a los menores, 4 de 4 (los otros 4 son m24 frente a m25).
m24 frente a m25: Opus prefiere m24 en 3 de 4 (lento-chelo, 2 de 2; lento-violín, dividido). G1:
m24 en los dos encargos. Coincide con G1 en 9 de 11.

**Externos (36 juicios, un orden):** el rival gana al sistema externo en **34 de 36** (J2: 61 de 72). Las dos
excepciones: en el vals, ext-mcs y ext-msk ganan a nuestra m24. Frente a los reales, maestros y menores, el externo
pierde siempre (24 de 24).

**Banco FLIP/STAY (52 juicios, las tres obras, los dos órdenes):**
- FLIP: el original gana **40 de 40**, con confianza 4–5, también en los FLIP enmascarados por un transporte o una
  enarmonía (J2: 39 de 40). Detecta el clímax aplanado (7 de 7), el bajo clavado (6 de 6), los regresos literales y
  el contraste sin ritmo propio.
- STAY: elige el original en 12 de 12, pero frente al transporte con **confianza 1** (ve que es la misma música y
  elige casi al azar) y frente a las enarmonías mal escritas o las ligaduras partidas, por la notación más limpia,
  lo que en un juez de partitura es correcto. Sin opción «iguales», no se puede pedir más.

**ejemplos2: la fila del clímax corregida con el corpus** (`anatomia-obras-redondas-corpus.md`, hallazgo 3: el
maestro repite su cima y la deja en el tema; la imitación guarda una sola, tardía). No arregla el Dvořák sin cima
(sigue `xx`) y no mejora nada:

| | ejemplos | ejemplos2 |
|---|---|---|
| Anclaje (14) | 14 | 13 |
| m24 del primer estudio (10) | 9 | 9 |
| Lesiones (24) | 21 | 21 |
| FLIP (40) | 40 | 40 |

La razón del fallo cambia y aclara la causa: en el original, el violín cae una novena al entrar en el c. 37; la
lesión, al bajar la cima una octava, suaviza esa costura. Opus prefiere la línea más «correcta» y, con ejemplos2,
lee además el Si♭5 aislado del original como «el clímax de una sola nota» de la imitación. **No era la fila: es la
preferencia de fondo por la conducción de voces correcta**, y este ítem la pone a prueba de lleno. Se queda la
condición `ejemplos`; ejemplos2 queda como prueba negativa.

**Estado frente a los criterios de §9:**
1. Anclaje: **sí** (14/14).
2. No empeora el anclaje: **sí**.
3. Coincide con G1 en volumen: frente a los maestros, **sí** (32 de 36 en m24, 11 de 12 en m25, todos los
   encargos, ningún par coherente al revés); frente al menor, no hay verdad con la que comparar.
4. Lesiones y FLIP/STAY: FLIP 40/40, STAY correcto; lesiones 21/24, con el Dvořák sin cima como fallo estable.
   **Casi.**

**Conclusión.** Opus aislado + ejemplos ya es un **segundo juez válido frente a los maestros** y un juez sensible en
el banco FLIP/STAY: puede cubrir lo que la cuota de Gemini no alcanza y votar en los pares de nuestras obras frente a
reales. Sus límites, medidos: sesgo de posición hacia B (17 de 48 elige A: hay que juzgar siempre en los dos
órdenes y contar solo los pares coherentes), y la preferencia por lo correcto, que hace que no sirva para decidir
entre una versión y otra que solo difieren en suavidad de línea. Frente al compositor menor no se puede usar como
verdad (G1 tampoco).

## 12. El juez frente al gusto del usuario y a las revisiones (16-12-2026)

El usuario precisó el objetivo: un evaluador que juzgue la **calidad** (si engancha y gustaría como una obra real) y
que diga si una **versión** mejora a otra. Se midió al mismo juez en los dos tipos de par del banco de discriminación
cuya respuesta no es «la real»: los 8 veredictos de escucha del usuario (`tipo = veredicto`) y 8 revisiones aceptadas
por el proceso (`tipo = revision`), en los dos órdenes (`lote-gusto.json`). Condición nueva `gusto`: cabecera neutra,
sin «una es de un compositor de primera fila», y la pregunta «¿cuál gustaría más a un público que ama la música
clásica: cuál engancha, se recuerda y apetece volver a oír?».

| Opus aislado | Veredictos del usuario (16) | Revisiones (16) |
|---|---|---|
| `gusto` | 5 | 6 |
| `ejemplos` | 8 | 7 |

**Azar en los dos.** El juez no ve la preferencia del usuario por «En vela» frente a «Primera luz» o «El camino
alto», ni la del Largo v6 frente al Dvořák op. 75/4. Con 8 pares la muestra es pequeña (8 de 16 tiene un intervalo
del 95 % de 0,28 a 0,72), pero basta para descartar un juez de gusto bueno. Las revisiones «aceptadas» no son
verdad: las aceptaron los propios jueces del proceso.

**Conclusión:** lo validado en §11 es un separador de procedencia y un detector de defectos gruesos, no un juez de
calidad ni de versiones. El replanteamiento, con la literatura, está en
[evaluador-calidad/README.md](evaluador-calidad/README.md).

## 10. Ficheros y cómo reproducir

| Ruta | Qué es |
|---|---|
| `juez-claude/juez_claude.py` | juez por pares aislado: `correr <condición> --modelo sonnet\|opus --n 4`, `informe` |
| `juez-claude/intruso.py` | prueba del intruso: `ver`, `correr <etiqueta>` (`INTRUSO_CHELO_ARRIBA=1` para `chelo8`), `informe` |
| `juez-claude/montar_lote.py`, `montar_banco.py` | lotes desde las claves del examen (`--normalizar` quita las fugas) y desde el banco FLIP/STAY; copian los textos a una carpeta de trabajo |
| `juez-claude/comparar_g1.py`, `informe_banco.py` | juicio a juicio frente a G1 (`evaluacion/juicios.jsonl`, solo lectura) y aciertos en el banco |
| `juez-claude/lote-*.json` | m24, m25, chelo-norm, ext, banco (§11) |
| `juez-claude/lote-lesiones.json` | las 12 lesiones del banco de discriminación, en los dos órdenes (los textos se copian a una carpeta temporal; la clave sale de `docs/calibracion-discriminacion/clave.b64`) |
| `juez-claude/respuestas/` | respuestas en bruto y veredictos por condición y modelo (`-lesiones`, las del banco de lesiones) |
| `juez-claude/respuestas-intruso/` | lo mismo para el intruso (`base-sonnet`, `chelo8-sonnet`) |

```powershell
python -I -X utf8 docs/investigacion/juez-claude/juez_claude.py informe
python -I -X utf8 docs/investigacion/juez-claude/intruso.py informe
```

Coste: ~1–3 min por juicio con Sonnet y ~3–5 con Opus. Van 466 juicios por pares (§11: 298 más), 72 de lesiones y 92 del intruso, a cuenta de la
suscripción de Claude Code (la sesión avisa de que la autenticación caduca entre el 16 y el 19-12: `claude auth
login`).

Fuentes: [Panickssery et al., «LLM Evaluators Recognize and Favor Their Own Generations»](https://arxiv.org/abs/2404.13076v1);
[Wataoka et al., «Self-Preference Bias in LLM-as-a-Judge»](https://arxiv.org/abs/2410.21819v1);
[«Mitigating Self-Preference by Authorship Obfuscation»](https://arxiv.org/html/2512.05379v1);
[«Do LLM Evaluators Prefer Themselves»](https://arxiv.org/html/2504.03846v3).
