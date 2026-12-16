# Examen fijo: línea base del método 2.4 (m24), 15-12-2026

Seis obras compuestas en modo autónomo con el método 2.4 (`examen/obras/m24/`), una por encargo, juzgadas a ciegas
por J2 frente a las referencias reales del examen: 3 maestros y 1 menor por encargo, cada par en los dos órdenes
(48 juicios, uno por subagente nuevo). La escala completa está en `examen/informe.md`.

## Resultado

Escala Bradley–Terry en modo estricto. «Frente a los maestros» es la fuerza de la obra menos la media de los maestros
de su encargo (0 = la media; −1,1 ≈ pierde 3 de cada 4 juicios), con su IC al 95 %.

| Encargo | Ganados | Frente a los maestros | Frente al menor | Crítico (ronda 2) |
|---|---:|---|---|---|
| lento-chelo | 6 de 7 | +0,91 (−0,93 a +2,74) | +2,76 (+0,16 a +5,35) | 3,4 |
| lento-violin | 5 de 8 | +0,10 (−1,41 a +1,62) | +1,62 (−0,74 a +3,97) | 3,0 |
| danza-compuesta | 5 de 8 | −0,03 (−1,64 a +1,58) | +2,10 (−0,17 a +4,38) | 3,0 |
| vals | 4 de 7 | −0,14 (−1,84 a +1,57) | +0,91 (−1,21 a +3,02) | 3,4 |
| rapido-brillante | 3 de 8 | −1,18 (−2,80 a +0,44) | +1,43 (−0,77 a +3,64) | 3,1 |
| neoclasico | 2 de 7 | −1,47 (−3,28 a +0,34) | +1,15 (−1,04 a +3,34) | 3,1 |

Dos juicios no entran en la escala estricta: atribuyen un nombre falso a la referencia (Brahms op. 39/15 y Massenet).
Las referencias de la gavota y del lento de violín también fueron «reconocidas» alguna vez: Gossec y Chaikovski, sin
certeza.

**Lectura literal.** Con 7–8 juicios por obra, ningún intervalo excluye el 0 frente a los maestros:
- los dos lentos, la danza y el vals están a la altura de la media de sus maestros;
- el rápido y la gavota quedan por debajo, aunque sin significación;
- frente al menor, solo el lento de violonchelo lo supera con el IC entero (+0,16 a +5,35).

Esto es la línea base del método: cualquier versión nueva se mide contra ella (README del examen, §5).

## Por qué no hay que creérselo todavía: el juez es circular

El resultado es demasiado bueno para tomarlo al pie de la letra.
- **Las obras se juzgan con la regla que se les enseñó.** Las instrucciones de J2 piden leer el bajo como una
  melodía, con dirección y meta. Es justo lo que el método 2 enseña al compositor: dúo melodía–bajo primero,
  repetición con un cambio colocado y cima reservada. En casi todos los juicios, la razón decisiva es la misma: «el bajo
  es una línea», «cambia una capa al volver», «la cima se reserva». El compositor y el juez comparten el vocabulario.
- **Algunos maestros pierden con la misma vara.** Brahms op. 48/1 pierde todos sus juicios en el vals (−2,82) y
  Schumann op. 127/5 pierde 5 de 6 en la danza. Lo que J2 llama «bajo de fundamentales y oom-pah» lo escriben también
  maestros de verdad, en piezas de carácter sencillo.
- **Las referencias del examen salen de Lieder y suites:** la voz pasada a cuerda y el piano tal cual. Nuestras obras
  están escritas para el dúo, y eso puede favorecerlas en «textura» y «diálogo».
- **Hubo dos fugas de nombres** (`examen/obras/m24/notas-metodo.md`): ningún compositor dice haber usado las
  referencias, pero un examen limpio no debería depender de esa declaración.

Es el defecto que ya conocíamos (memoria «juez circular»): **J2 mide si la obra cumple nuestra teoría de lo que hace
bueno a un maestro.** La teoría está bien fundada (sale de 168 maestros del corpus), pero no es la calidad.

## Qué hace falta

1. **Un juez que no sea Claude** (revisión experta, 1.3). Pasa antes el banco FLIP/STAY, sobre los mismos kits y con
   corrección del sesgo de orden. Candidato inmediato: otro LLM de otra familia, Gemini por CLI, en texto. Si un
   juez independiente pone el lento de violonchelo por debajo de los maestros y J2 por encima, la escala de J2 está
   inflada por circularidad.
2. **Rondas adaptativas** (`examen.py montar m24 --pares 2`) para estrechar los intervalos: con 8 juicios por obra la
   escala aún no separa nada.
3. **Cerrar las fugas:** un registro de juicios del examen aparte, que el compositor no pueda leer.
4. Las fricciones del método recogidas por los compositores (`examen/obras/m24/notas-metodo.md`), cada arreglo
   medido con el examen.

## Candidatos para la versión m25 del método

Decidido el 15-12-2026 con las fricciones de `examen/obras/m24/notas-metodo.md` y las propuestas de la comparación
con sistemas externos (`docs/investigacion/repos-externos/comparacion.md`). Cada cambio entra solo si el examen no
empeora ningún encargo, y con un juez que no sea solo J2: el veredicto de J2 sobre esos cambios sería circular.

| Prioridad | Cambio | Ataca | Por qué ahora |
|---|---|---|---|
| 0 | **Errores de escritura que ve G1** (hecho): `[choque de manos]`, `[grave cerrado]` y `[disonancia suelta]` en el analizador (`analisis_escritura.py`), calibrados con los maestros (P95); los dos primeros **no se pueden licenciar**. Reglas `piano.choque-manos`, `piano.grave-cerrado` y `arm.disonancia-suelta` | Los defectos concretos de G1 (`docs/investigacion/errores-escritura-g1.md`) | G1 es el juez válido. En lento-chelo, 14 avisos quedaban tapados por licencias, dos de ellos en compases que señala G1 |
| 0 | **Auditar las licencias:** cuántos avisos tapa cada obra y si la justificación es musical | Licencias usadas para pasar la compuerta | Ídem |
| 1 | **Liquidación progresiva** hacia la cadencia y en la coda, con un aviso calibrado con las codas del corpus (tolerando los pedales cadenciales) | n.º 15 (coda que repite), n.º 20 (clímax de un tiempo) | Los dos encargos peor situados (rápido y gavota) cierran con codas que repiten una fórmula, según los jueces |
| 2 | **Oficio de la costura:** relevo con solape o con un silencio de un pulso, quien recibe no entra más débil, y la nota característica antes de la cadencia que modula | n.º 25 y n.º 26 | Nada lo comprueba hoy |
| 3 | **Integridad del proceso:** plan congelado (el primer plan, guardado), diff por compás entre versiones y bitácora de pasos | El fork que escribió el `.ly` de una vez y los planes reescritos en F8 | El examen mide el método solo si el compositor lo sigue |
| — | Las fricciones de `notas-metodo.md`: licencias de tramo, clímax en lo rápido, exenciones del neoclásico, separar el registro de juicios del examen | — | Son arreglos de herramienta: entran juntos y se comprueba que no empeora nada |

Quedan para después: las reglas de la segunda línea (riesgo de pastiche: hay que calibrarlas antes), la variante que
conserva el ritmo, los retoques idiomáticos y el microtiempo del intérprete. La comprobación de octava y de notas
mudas en el audio de cada instrumento corresponde a la línea de sonido (`cuerda_swam.py`, `sfz.py`).

## La línea base con G1, completa (15-12-2026, 22:00)

35 juicios de G1 sobre m24 (los 13 últimos, un orden por par para ahorrar cuota). Posición frente a los maestros,
con el anclaje de G1 (`examen/informe-G1.md`):

| Encargo | G1: ganados | G1 frente a los maestros | J2 frente a los maestros |
|---|---:|---|---|
| lento-violin | 0 de 7 | −2,68 (−4,79 a −0,58) | +0,10 |
| lento-chelo | 0 de 7 | −2,58 (−4,69 a −0,46) | +0,91 |
| danza-compuesta | 1 de 5 | −1,89 (−4,05 a +0,27) | −0,03 |
| vals | 0 de 3 | −1,64 (−4,11 a +0,83) | −0,14 |
| rapido-brillante | 0 de 2 | −1,61 (−4,48 a +1,25) | −1,18 |
| neoclasico | 1 de 2 | −0,65 (−3,29 a +1,98) | −1,47 |

**G1 y J2 ordenan los encargos al revés** (Spearman ρ = −0,94). Donde J2 nos ve más cerca de los maestros (los lentos,
donde más ha trabajado el método 2) es donde G1 nos ve más lejos; el neoclásico, que J2 pone el último, es para G1 el
mejor. Es la firma de un juez que mide nuestra rúbrica: premia los encargos en que la rúbrica se ha aplicado más. Con
G1, la prioridad es la opuesta a la que marcaba J2: primero los lentos (m25 los rehace), luego danza y vals.

## m25 en los lentos: rechazada (15-12-2026, 23:00)

Método m25 = m24 + los avisos de escritura de G1 (choque de manos y grave cerrado, no licenciables), ≤ 4 licencias,
sin panel J2 y una sola crítica. Obras en `examen/obras/m25/`. Juez: G1, 12 juicios.

| | lento-chelo | lento-violin |
|---|---|---|
| Analizador | 0 errores, 0 avisos, 0 licencias | 0 errores, 0 avisos, 2 licencias |
| Frente a las referencias | 0 de 4 | 0 de 4 |
| m25 frente a m24 (dos órdenes) | 1–1 (elige B las dos veces): +0,59, IC −1,64 a +2,81 | **0–2**: −0,85, IC −2,97 a +1,27 |
| Regla de aceptación | sin decidir | sin decidir (a favor de m24) |

**Lectura.**
1. **Quitar los errores de escritura no acerca a los maestros.** Los avisos nuevos salen a 0, pero G1 sigue sin dar
   un juicio a m25 y prefiere m24 en el violín con confianza 5. Lo que G1 elogia de m24 frente a m25 (modulación a la
   dominante, contramelodía, clímax napolitano, bajo cromático que rearmoniza el regreso) es justo lo que m25 perdió:
   un compositor que escribe para no disparar avisos escribe más pobre.
2. **Lo que G1 critica en nuestras obras** (47 razones sobre m24 y m25, conteo por palabras): choques y enlaces
   torpes en 41, acompañamiento mecánico o de fórmula en 35, repetición literal en 14, forma cuadrada en 11,
   armonía estática en 11 y grave turbio en 8. Dos defectos de m25 no los ve el analizador: los arpegios graves y
   turbios (el aviso mira acordes cerrados, no arpegios) y la 2.ª entre voces en la semicadencia ([D4 Eb4], c. 4).
3. **El encargo del violín fija 8 + 8 + 8 + 8** y el compositor lo leyó como frases cuadradas; G1 castiga la
   simetría rígida. La medida del encargo no obliga a frases sin extensión, elisión ni variación del consecuente.
4. **Error de montaje encontrado por G1:** m24 y m25 compartían `salida/<encargo>/`, y el kit m25 frente a m24 llevaba
   m25 dos veces. Arreglado en `compilar.carpeta_salida` (`salida/examen-<versión>-<encargo>/`).

**Siguiente palanca (m26):** el crítico del bucle es Claude y comparte nuestro gusto (S1, J2). Probar como crítico de F9
a **G1 frente a piezas del corpus que no son del examen**: un juicio por borrador, que nombra los compases flojos con el
vocabulario de un juez que no es Claude. Riesgo a vigilar: ajustarse a G1 (Goodhart). Por eso, nunca las referencias
del examen, y la aceptación sigue en el examen.

## m26 en los lentos: G1 como crítico de F9 (16-12-2026)

Método m26 = m24 revisada en F9 con **el crítico G1** (`docs/investigacion/juez-gemini/critico_g1.py`,
`prompt-critico.md`) en lugar del crítico Claude: el borrador, a ciegas, frente a una obra del corpus que **no** está en
el examen (la herramienta se niega si lo está), con el mismo marco neutro del juez G1 y la petición de los 3–5 pasajes
flojos de cada pieza y qué conservar. Dos rondas por obra, solo correcciones locales (la lección de m25: nada de
quitar material). Contrastes: lento-chelo, Mendelssohn op. 19/6 y Beethoven op. 79/2; lento-violin, Mendelssohn
op. 85/1 y Schumann op. 28/2. Obras en `examen/obras/m26/` (con `critica-g1-N.md`, la respuesta del compositor a cada
punto y `notas.md`). Coste: 4 juicios de G1 de crítica + 12 de examen.

| | lento-chelo | lento-violin |
|---|---|---|
| Analizador | 0 errores, 0 avisos | 0 errores, 0 avisos |
| Crítico G1 (ronda 1 → 2) | gana la obra real, confianza 5 → 5 | igual |
| Frente a las referencias | 0 de 4 (también pierde con el menor) | 0 de 4 (también pierde con el menor) |
| **m26 frente a m24 (dos órdenes)** | **2–0**, confianza 5 y 5 | **2–0**, confianza 5 y 5 |
| Escala frente a los maestros (m24 → m26) | −2,88 → **−1,44** (a la altura de Müller, −1,50) | −2,64 → **−1,64** (Claribel, −1,34) |
| m26 − m24 | +1,44, IC 95 % −0,76 a +3,65 (IC 80 % −0,00 a +2,88) | +1,00, IC 95 % −1,03 a +3,03 |
| Regla de aceptación | sin decidir (a favor de m26) | sin decidir (a favor de m26) |

**Lectura.**
1. **Es la primera versión que mejora a m24 según un juez que no es Claude:** 4 de 4 juicios directos con confianza 5
   (por azar, 1 de 16) y la escala sube 1–1,5 puntos en los dos encargos, hasta el nivel de los compositores menores
   del examen. No llega a la regla (IC 95 % con el 0 dentro) y sigue sin ganar un solo juicio a una obra real.
2. **Circularidad parcial.** El crítico y el juez son el mismo modelo. Las obras de contraste no son las del examen y
   G1 no ve la obra anterior en la crítica, pero parte de la mejora puede ser «escribir para G1» (Goodhart). Lo que
   corrigieron los compositores es sobre todo oficio comprobable (8.as paralelas, 7.as sin resolver, choques, tríadas
   aumentadas sin función, enlaces al clímax), no gusto: eso hace pensar en mejora real, pero falta un juez de otra
   familia que lo confirme.
3. **G1 acierta unos 4 de cada 5 puntos.** Los falsos: lee mal la función de una nota (cromatismo en una voz llamado
   falsa relación, 3.ª que está en el violín, apoyatura idiomática como error) o cita mal el compás. Hay que comprobar
   cada punto en la partitura en texto, como con el crítico Claude.
4. **G1 contra el canon.** En las dos obras y las dos rondas G1 pidió lo que las reglas prohíben: variar el consecuente
   (`rep.inmediata`, `[plantilla de bajo]`), devolver el canto a la cuerda en la B (`forma.b-lento`) y acortar la
   pedal de dominante. Se rechazó siempre. Es la candidata a probar en m27: G1 juzga mejor a quien varía la
   repetición, y el canon salió de J2, que es circular.
5. **Corregir baja la voz interior** (chelo 73 % → 45 %, violín 68 % → 43 %; mínimo de los maestros, 27 %) y crea avisos
   nuevos en cada pasada: las correcciones de la ronda 2 encontraron dos defectos que había metido la 1.
6. **El veredicto del crítico no se mueve** (confianza 5 en las dos rondas): sirve para encontrar defectos, no para medir
   si la revisión mejora. Eso lo hace el examen.

**Confirmación con el segundo juez** (Opus aislado + ejemplos, `juez-claude/juez_claude.py correr ejemplos --modelo
opus --lote lote-m26.json`, los 20 juicios de `m26-r1` en los dos órdenes; respuestas en
`juez-claude/respuestas/ejemplos-opus-m26*`):

| | m24 | m25 | **m26** |
|---|---:|---:|---:|
| lento-chelo: gana a una real (juicios) | 1 de 8 | 1 de 8 | **3 de 8** |
| lento-violin: gana a una real (juicios) | 0 de 8 | 0 de 8 | **1 de 8** |

- **Frente a las reales, que es su uso validado, Opus también ve la mejora:** 4 de 16 juicios frente a 1 de 16 de m24.
  Son pares divididos (gana en un orden y pierde en el otro, con su sesgo hacia B): m26 pasa de «pierde siempre» a
  «a veces», no a ganar. Pares coherentes en contra: Schubert D 772, Brahms op. 6/5, Mendelssohn op. 86/3 y Claribel.
- **m26 frente a m24, directo:** en el chelo, dividido (elige A las dos veces); en el violín, **prefiere m24 en los dos
  órdenes** (confianza 4 y 3). Es justo el uso en que este juez no vale (versiones de la misma obra; ver
  `juez-claude-valido.md` §11), pero queda anotado: G1 y Opus no coinciden en el directo del violín.
- **Lectura:** la mejora de m26 se sostiene con un juez de otra familia allí donde ese juez es fiable (frente a las
  reales), así que no es solo «escribir para G1». Su tamaño es modesto.

**Siguiente:** extender m26 a los otros cuatro encargos (danza, vals, rápido, neoclásico) para que la regla pueda
decidir la versión; y, en paralelo, m27 = m26 sin `rep.inmediata` ni `forma.b-lento` en los lentos.

## m27 en los lentos: la repetición con otra textura (16-12-2026)

Método m27 = m26 + **repetición inmediata con la misma melodía, el mismo bajo y la misma armonía, pero otra textura
del piano** (contracanto de la m.d., otra figuración, otro registro), la cuerda con una línea cantable en la B
(chelo) y elisiones o extensiones de frase dentro de los bloques de 8 (violín); una ronda del crítico G1 (Mendelssohn
op. 30/6 y Beethoven op. 13/2). Las reglas `rep.inmediata` y `forma.b-lento` no se quitan: el corpus dice que los
maestros casi nunca rearmonizan la repetición, y lo que G1 castigaba era la **copia nota por nota de todo el
pentagrama**, no la melodía repetida. Obras y notas en `examen/obras/m27/`.

| | lento-chelo | lento-violin |
|---|---|---|
| Analizador | 0 errores, 0 avisos | 0 errores, 0 avisos |
| Crítico G1 | gana la real (5); ya no dice «copia» ni «relleno en la B» | gana la real (5); elogia la textura de a′; la forma le sigue pareciendo cuadrada |
| **m27 frente a m26 (G1, dos órdenes)** | **2–0**, confianza 5 y 5 | **2–0**, confianza 5 y 5 |
| Frente a las referencias (G1) | 0 de 4 (también pierde con Müller) | 0 de 4 (también pierde con Claribel) |
| Escala G1 frente a los maestros, m24 → m26 → m27 | −3,02 → −2,06 → **−1,18** | −2,82 → −2,24 → **−1,53** |
| m27 − m24 (escala G1) | +1,83, IC 95 % −0,60 a +4,27 (IC 80 % +0,24 a +3,42) | +1,29, IC 95 % −0,97 a +3,55 |
| Opus aislado + ejemplos: gana a una real | 2 de 8 (m26: 3; m24: 1) | 1 de 8 (m26: 1; m24: 0) |
| Opus, m27 frente a m26 (dos órdenes) | m26 las dos veces (3, 3) | m27 las dos veces (3, 2) |

**Lectura.**
1. **Con G1, la cadena es limpia: 8 de 8 juicios directos a favor de la versión nueva** (m24 → m26 → m27), todos con
   confianza 5, y la escala sube ~1,3–1,8 puntos en total. Ningún paso pasa la regla del IC 95 % por separado (con 5–11
   juicios por obra el intervalo mide ±2), pero el IC 80 % de m27 − m24 ya excluye el 0 en el chelo.
2. **Con Opus, la mejora frente a las reales es de m24 a m26** (1 → 4 de 16), y m27 queda igual (3 de 16). El directo
   m27–m26 se parte (chelo a m26, violín a m27), en el uso en que Opus no es fiable.
3. **Ningún juicio de G1 gana a una obra real**, tampoco a los menores; no es la meta (criterio del usuario, 16-12-2026: ganar a un maestro sería casi imposible o un error del juez, y desearlo sesga la evaluación). La medida es **la distancia en la escala**, versión a versión; un juicio ganado a un maestro se revisa con sospecha (pistas del kit, reconocimiento). Lo que queda, según el crítico:
   la forma cuadrada del violín (el encargo fija 8 + 8 + 8 + 8 y G1 no oye las elisiones como forma), la «rigidez
   rítmica» de la A del chelo y la falta de protagonismo de la cuerda en la B (en el chelo canta el piano, por plan).
4. **Fricciones del analizador** (de las notas de los compositores): una licencia silencia todos los avisos de su
   compás, no solo el de su regla (tapaba 5.as y 8.as reales de m26); `[repetición rearmonizada]` compara clases de
   altura, no el cifrado; no ve paralelas separadas por una corchea de paso; `evaluador.py --frente-a` da Δ 0 entre
   m26 y m27 porque no ve textura ni contracanto. Y no compilar la obra mientras corre `critico_g1.py`: el texto salió
   con las notas duplicadas.
5. **Pistas del kit** (hilo del juez Claude, `juez-claude-valido.md` §7): en lento-chelo las reales llevan «Violín» en
   la octava 5 y las nuestras «Violonchelo»; nuestras obras llevan el tempo exacto del encargo. No afecta a los
   directos entre versiones. Se normalizará en `examen.py` al empezar la próxima línea base, no a mitad de serie.

**Decisión.** La repetición con textura nueva entra en el método (`rep.inmediata`: el cambio colocado puede ser la
textura del acompañamiento, con melodía, bajo y armonía iguales). Siguiente: la forma (frases que respiran dentro de
la medida fija) y el ritmo de la A; y los cuatro encargos restantes con el método actual cuando haya cuota.

## m28: ¿compone el método de base al nivel de m27? (16-12-2026)

m28 = obra **nueva desde cero** en los dos lentos, con el método actual (2.4 + crítico G1 en F9, dos rondas, y
`rep.inmediata` con textura), en modo autónomo y sin ver m24–m27 ni sus críticas. Pregunta del usuario: ¿el sistema
mejora a fuerza de iterar sobre la misma pieza, o ya sabe hacer piezas como m27 de entrada? Obras y notas en
`examen/obras/m28/`.

| | lento-chelo | lento-violin |
|---|---|---|
| Analizador | 0 errores, 0 avisos (2 licencias) | 0 errores, 0 avisos |
| Crítico G1 (2 rondas) | gana la real (5, 5); defecto de fondo: la melodía de A en bloques de un compás, ritmo rígido | gana la real (5, 5); 6.ª alemana mal invertida, 8.as, molde rítmico de dos compases |
| m28 frente a m27 (G1, dos órdenes) | **m27 2–0** | **1–1** |
| Frente a las referencias (G1) | 0 de 4 | 0 de 4 |
| Escala G1 frente a los maestros | m24 −3,07 · **m28 −2,68** · m26 −2,07 · m27 −0,96 | m24 −2,90 · m26 −2,32 · **m28 −2,09** · m27 −1,70 |
| m28 − m24 (G1) | +0,39 (IC 80 % −1,35 a +2,13) | +0,81 (IC 80 % −0,76 a +2,39) |
| m28 − m27 (G1) | −1,72 (IC 80 % −3,28 a −0,16) | −0,39 (IC 80 % −1,71 a +0,92) |
| Opus + ejemplos: gana a una real | 1 de 8 (m27: 2; m24: 1) | 3 de 8 (m27: 1; m24: 0) |

**Lectura.**
1. **De base, el método ya compone algo mejor que m24, pero no al nivel de m27.** En el violín, m28 queda entre m26 y
   m27 (empata con m27 en el directo); en el chelo, cerca de m24 y por debajo de m27 (IC 80 % sin el 0). La media de los
   dos: +0,6 sobre m24, frente a +1,6 de m27.
2. **Lo que da m27 y no da el método:** m27 acumuló tres rondas de G1 y dos revisiones dirigidas sobre la misma pieza
   (de m24, que además pasó el panel J2 completo). La iteración funciona; lo aprendido en ella pasa al método solo en
   parte (la regla de la repetición con textura).
3. **El defecto que no corrige una crítica local:** la melodía de A del chelo hecha de bloques de un compás (lo dicen el
   ancla de J2 y G1 en las dos rondas). Es de F5 (el tema), no de F9: dos rondas de correcciones locales no lo arreglan.
4. La regla del examen da «alarma» en el chelo porque compara con la versión anterior (m27), que es una revisión de otra
   pieza; para m28 la comparación útil es con m24 (las dos son primeras versiones del método).
5. **Fricciones del método** (notas de los compositores): `eleg.registro` pide escribir en `evaluacion/juicios.jsonl`,
   que el examen prohíbe; el kit de particellas no tiene herramienta; no hay criterio para un empate 2–2 en el ancla ni
   para arbitrar rondas de G1 contradictorias; el validador no acepta `Ger+6` ni armonías «sobre pedal»; el analizador
   compara la armonía en partes iguales del compás y obliga a reescribir cifrados; el coste (10 subagentes J2 + 2 rondas
   de G1 por obra).

**Siguiente:** subir la base. Reunir los defectos que G1 repite en todas sus críticas de nuestras obras (m26–m28, 10
críticas) y llevar los que son de concepción (tema en bloques de un compás, molde rítmico, forma cuadrada) a F5–F6, que
es donde se deciden; los de escritura ya los cubren el analizador y las rondas de G1.

## m29: las cinco técnicas de concepción suben la primera versión (16-12-2026)

m29 = como m28 (obra nueva desde cero, crítico G1 en F9, dos rondas, sin ver versiones anteriores) **más las propuestas
P1–P5** de `docs/investigacion/defectos-recurrentes-g1.md` §4: piano en tres planos con el centro lleno (P1), la cuerda
también canta en la B (P2), el tema como oración (P3), el clímax escrito en la textura (P4) y el regreso como dúo nuevo
(P5). Lo único distinto de m28 son esas técnicas: m29 − m28 mide su efecto en la primera versión.

| | lento-chelo | lento-violin |
|---|---|---|
| Analizador | 0 errores, 1 aviso con licencia | 0 errores, 0 avisos |
| Crítico G1 (2 rondas) | ya no señala cuerda sin canto ni clímax mal ganado (lo manda conservar); sigue: el regreso, que entra sobre el 6/4 de la dominante | ya no señala piano delgado, cuerda sin canto ni tema en bloques; sigue: el regreso literal |
| **m29 frente a m28 (G1, dos órdenes)** | **2–0**, confianza 5 | **2–0**, confianza 5 |
| Frente a las referencias (G1) | 0 de 4 | **gana a Claribel (el menor)**, confianza 4, sin reconocerla; 0 de 3 frente a los maestros |
| Escala G1 frente a los maestros | m24 −3,16 · m28 −3,18 · **m29 −1,44** · m27 −1,10 | m24 −3,08 · m28 −2,60 · m27 −1,96 · **m29 −1,11** |
| m29 − m28 (G1) | +1,73 (IC 95 % −0,75 a +4,22; **IC 80 % +0,11 a +3,36**) | +1,49 (IC 95 % −0,67 a +3,65; **IC 80 % +0,08 a +2,90**) |
| m29 − m27 (G1) | −0,35 (IC 80 % −2,05 a +1,35) | +0,85 (IC 80 % −0,64 a +2,33) |
| Opus + ejemplos: gana a una real | 1 de 8 (m28: 1) | 1 de 8 (m28: 3) |
| Opus, m29 frente a m28 (dos órdenes) | m28 las dos veces | m29 las dos veces |

**Lectura.**
1. **De base, con P1–P5, el método compone al nivel de m27** (la versión pulida con tres rondas de G1 y dos revisiones
   dirigidas): el chelo queda a 0,35 de m27 y el violín por encima. Respuesta a la pregunta del usuario: lo aprendido
   iterando ya pasa a la primera versión.
2. **4 de 4 juicios directos frente a m28, todos con confianza 5**; el IC 80 % excluye el 0 en los dos encargos. El
   IC 95 %, no (con 5–7 juicios por obra no se puede): la regla del examen sigue «sin decidir».
3. **El segundo juez no lo confirma.** Opus aislado + ejemplos da m29 2 de 16 frente a las reales (m28: 4) y se parte en
   el directo (uso en que no es fiable). Las técnicas salieron de las críticas de G1 y es G1 quien las premia: hay riesgo
   de Goodhart. A favor de que es oficio y no gusto: cada técnica es de los maestros románticos, y G1 dejó de nombrar los
   defectos que atacan (no se limitó a subir la nota).
4. **El triunfo frente a Claribel** se revisó con sospecha (criterio del usuario): G1 no la reconoce y razona con la
   música (repeticiones literales y acompañamiento invariable de la otra pieza). Es un menor; no cambia la lectura.
5. **Lo que queda, en las dos obras, es el regreso.** G1 castiga la melodía literal de A en el regreso aunque lleve bajo
   nuevo (P5), y en el chelo lee la entrada sobre el 6/4 de la dominante como reexposición fallida. Choca con
   `rep.regreso-literal` y con P5: es la siguiente pregunta (¿el regreso varía también la melodía en el sitio conocido?).

**Decisión.** P1–P5 entran en el método como `references/concepcion.md` (solidez H, probado en lo lento), en la tabla de
fases (F4 P5, F5 P3, F6 P1, P2 y P4) y en dos reglas (`mel.contracanto` ya no pide la línea «más lenta» cuando la cuerda
cede el canto; `tex.figura`: sostenida no es invariable). Pendiente: confirmarlo con un juez de otra familia y en lo
rápido.

## m30: el regreso con la melodía transformada (16-12-2026)

m30 = m29 con el regreso reescrito (cabeza literal en la tónica, la melodía cambia en el sitio conocido, 43–60 % de los
compases), contra la cifra de `rep.regreso-literal`; sin rondas de G1. En el violonchelo, además, el regreso entra sobre la
tónica (en m29, sobre el 6/4 de la dominante). Lo demás, nota por nota igual que m29.

| | lento-chelo | lento-violin |
|---|---|---|
| m30 frente a m29 (G1, dos órdenes) | 1–1 | **2–0** (confianza 4) |
| Frente a las referencias (G1) | 0 de 4 | gana a Claribel (el menor); 0 de 3 frente a los maestros |
| Escala G1 frente a los maestros | m29 −1,59 · **m30 −1,86** | m29 −1,71 · **m30 −0,95** |
| m30 − m29 (G1) | −0,28 (IC 80 % −1,72 a +1,17) | +0,77 (IC 80 % −0,55 a +2,08) |
| Opus + ejemplos: gana a una real | 1 de 8 (m29: 1) | 3 de 8 (m29: 1) |
| Opus, m30 frente a m29 | m29 las dos veces | 1–1 |

(La escala de m29 se mueve al añadir juicios: −1,44 → −1,59 en el chelo; −1,11 → −1,71 en el violín.)

**Lectura.** En el violín, donde el regreso era literal entero, transformarlo gana (G1 2–0, Opus 3 de 8 frente a las reales,
la mejor cifra de las versiones lentas); en el chelo, donde el regreso ya cambiaba 5 de 10 compases, añadir un adorno no
mueve nada. Coincide con el estudio paralelo `docs/investigacion/repeticion-frente-a-maestros.md`: en lo lento repetimos
de más la melodía de frases enteras y cambiamos la capa equivocada (lo de debajo); el maestro deja quieto el acompañamiento
y **recompone la continuación** de la melodía, no la adorna. m31 prueba esa norma entera (2.ª frase y regreso, sobre el
acompañamiento de la primera vez, con ecos cortos).

## m31: la norma del maestro en lo lento (16-12-2026, juicio de G1 pendiente)

m31 = m29 con lo que pide `docs/investigacion/repeticion-frente-a-maestros.md`: 2.ª frase y regreso con la cabeza literal
(2–4 c.) y la continuación recompuesta, sobre el acompañamiento de la primera vez, y ecos cortos. Sin rondas de G1.
Violín: a′ pasa del 100 % al 38 % de melodía literal y a″ del 88 % al 50 %; el piano conserva la figura de a (0 → 88–100 %);
compases literales de la obra, 45 % → 21 %. Chelo: el regreso entra en la tónica, cabeza y secuencia del giro; figura del
piano igual en el 60–75 %; ecos del 5 al 11 %. Analizador: 0 errores y 0 avisos en las dos.

- **Opus + ejemplos:** gana a una real 0 de 8 (chelo) y 2 de 8 (violín), frente a 1 y 3 de m30; en el directo frente a
  m30, 1–1 en el chelo y m30 2–0 (confianza 4) en el violín. No es fiable entre versiones, pero no hay señal de mejora.
- **G1:** lote de 16 juicios (`lote-m31.json`: frente a las referencias, a m30 y a m29, con `m31-r2` para m29) sin
  correr: la cuota de Gemini se agotó con m30 y se renueva en ~6 días (límite semanal, no de horas). Hasta entonces, m31
  no se acepta ni se descarta.
- **Idiolecto** (`herramientas/idiolecto.py`, diagnóstico de grupo, no juez; suma z, maestros +0,72 y menores −0,45 de
  media): violín m29 −0,65 · m30 −0,38 · **m31 +1,04** (supera al 69 % de los maestros); chelo m29 −0,30 · m30 −0,24 ·
  m31 −0,17. Va en la dirección del estudio (la melodía que establece sus propias normas al recomponer la continuación),
  pero la herramienta sube también con «repetir en bloque con un cambio», que es en parte lo que hace m31: no decide.

## m29 fuera de lo lento: compuestos hasta F8, a la espera de G1 (16-12-2026)

Vals («Vals del mirador», la menor, 48 c.), rápido brillante (la mayor, 48 c.), danza (tarantela «La carta sin enviar», sol
menor, 42 c.) y neoclásico (gavota con musette «Campanas en la nieve», re mayor, 34 c.), desde cero con el método actual
(2.4 + P1–P5, J2 local para elegir). Analizador: 0 errores y 0 avisos en los cuatro al terminar F8. Notas en cada carpeta.

**P1–P5 fuera de lo lento.** P3 (oración), P4 (clímax en la textura) y P5 (regreso con dúo nuevo) encajan en todos los
caracteres; en la danza y el neoclásico los jueces de particellas citan P5 como razón de su voto. P2 se cumple a medias en
lo rápido (el encargo pide brillo del violín). **P1 (piano en tres planos) es la que peor viaja**: no cabe a 2/4 = 132, choca
con el «oom-pah» en el vals y con la sequedad neoclásica; cada compositor la adaptó. Si se confirma, P1 debe pasar a ser
«por carácter».

**Antes de la F9** (el analizador cambió después de F8; `docs/investigacion/fricciones-analizador-2.md`):
- danza: 8.as Re5/Re4 → Do5/Do4 entre violín y m.d. en c. 1→2 (las ocultaba la anacrusa) y `[ritmo]` en el límite (67 %);
- neoclásico: `[clímax]`, el plan da B2 al piano pero la cima es del violín: partir B2 en el c. 23;
- vals: 19 licencias, 8 de ellas `[repetición rearmonizada]` justificadas como secuencia: que el crítico mire si es la
  rearmonización del pastiche;
- rápido brillante: clímax al 98 % (lo fija el encargo, 16 + 16 + 16 sin coda).
