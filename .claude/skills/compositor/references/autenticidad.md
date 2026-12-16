# Autenticidad: qué delata un pastiche y qué suena a obra real

Lecciones de la **prueba del falsificador** (`herramientas/falsificador.py`): jueces expertos que
reciben a ciegas la melodía y el bajo de una pieza auténtica y de una imitación, y deben decir cuál
es cuál. Ronda 1 con «Arioso en re» v1 (13-12-2026): **6 de 6 jueces** detectaron la imitación, con
un 70–85 % de confianza y razones casi idénticas. Lee esto **antes de planificar** una obra «a la
manera de»: las comprobaciones automáticas (analizador, distancia de estilo 0,00, sin copia) no
vieron nada de lo que vieron los jueces.

## 1. Delatores del pastiche (lo que los seis jueces señalaron)

| Delator | Cómo se manifiesta | Qué hace la obra real |
|---|---|---|
| **Plantilla rítmica en el bajo** | El mismo ritmo (p. ej. negra con puntillo + corchea en la misma nota) en todos los compases, también en las cadencias | El bajo cambia de textura cada pocos compases: pedal en corcheas, negras que caminan, corcheas que suben, notas largas, silencios, saltos de octava en la cadencia |
| **Molde melódico** | La misma figura de medio compás 30–40 veces («nota larga + tres semicorcheas») | Una figura gobierna el afecto, pero la disminución cambia: fusas, seisillos, tresillos, saltos de octava, síncopas, notas tenidas sobre la barra |
| **Consonancia en el tiempo** | Las notas largas caen siempre en nota del acorde | La nota larga es a menudo **la disonancia**: retardo 7–6, 4–3 o 9–8 preparado y ligado, o apoyatura que resuelve bajando |
| **Rejilla armónica** | Un acorde por medio compás, siempre en el pulso, sin pedales | El ritmo armónico respira: pedales de 1–2 compases, cuatro acordes en la cadencia, armonía que cambia a contratiempo por los retardos |
| **Catálogo en fila** | Círculo de quintas, después bajo cromático, después dominantes secundarias: los recursos «de libro», uno tras otro y sin sorpresa propia | Un recurso al servicio de un afecto; giros propios: mezcla modal (iv menor en mayor), ♭II, cadencia frigia, una pausa |
| **Registro moderno** | El bajo baja a re1 o fa♯1 (octavas de piano); final con escala que se hunde | Bajo de continuo ≥ do2 (el violonchelo); cadencia final con trino en el registro del solo |
| **Forma cuadrada** | Frases de 4 + 4; la reexposición literal con un adorno simbólico | *Fortspinnung*, frases de 3, 5 o 7 compases, elisiones; si vuelve el comienzo, vuelve entero en otra tonalidad o registro (lógica de ritornello, §2), no con un adorno simbólico. *Matizado el 15-12-2026: «transformado» no quiere decir variado en cada compás* |
| **Puntuación uniforme** | Después de cada cadencia, siempre silencio y anacrusa de tres semicorcheas | Cada cadencia se enlaza de forma distinta: elisión, bajo que sigue solo, pausa general, eco |
| **Piezas redondas** | Una pieza cerrada «de ejercicio» | (Sesgo de la prueba: compara extractos de igual longitud sin el final) |

### Ronda 2 (v2, recompuesta desde el bajo): de 100 % a ~70 % de acierto

La v2 ya engañó a dos jueces: uno tomó la imitación por el Arioso de Bach. Los que acertaron
coincidieron en estos delatores:

| Delator | Ejemplo en la v2 | Remedio |
|---|---|---|
| **Catálogo concentrado** | Lamento cromático, iv menor, napolitana, dos pedales y subida cromática, todo en 13 compases | Un color fuerte por pieza (aquí, la napolitana); el resto, diatónico |
| **Tic rítmico** | Corchea con puntillo y semicorchea en casi todos los compases | Como mucho uno de cada tres compases; nota larga, síncopa y grupos de cuatro |
| **Sensible abandonada** | La♯ sobre si, y salto a re (c. 9–10) | Toda sensible resuelve, aunque sea una octava más arriba |
| **Bajo cromático desnudo** | La–la♯–si con la melodía callada (c. 8–9) | Si la melodía calla, el bajo hace una cadencia clara, no un cromatismo |
| **Sin motivo que vuelva** | Cada frase, un gesto barroco distinto | El motivo de la cabeza vuelve transformado (otra tonalidad u otro registro), como las secuencias de Bach |
| **Deriva tonal** | Re → la → si → re → mi en 13 compases | Pocas regiones, cada una con su cadencia |

**Lo que funcionó** y conviene conservar:
- la cadena de retardos 7–6 sobre el bajo que baja;
- el *bassetto* con el teclado callado;
- la apoyatura larga en la cima sobre el 6/4;
- la anticipación cadencial y la terminación de trino escrita.

**Fallos de la prueba**, ya corregidos:
- El nombre de la carpeta daba pistas («arioso-r2b»). Ahora se usan nombres neutros.
- La ortografía era siempre con bemoles («Bb» por la♯). Ahora sigue la tonalidad.

## 2. Señales de autenticidad (lo que los jueces leyeron como «real»)

- ***Bassetto***: el bajo sube al registro de tenor y el teclado calla, y después vuelve de golpe al grave para la cadencia.
- **Silencios del bajo**: toca solo en el primer tiempo y deja sola a la melodía; calla antes de la cadencia final mientras la melodía hace una pequeña cadenza sobre la ♭II.
- **Escritura idiomática del instrumento**: bariolage, notas pedal alternadas, cruces de cuerda, arpegios de dos octavas; en la voz, *messa di voce* y alturas repetidas que declaman un texto.
- **Bloques transportados**: un bloque de 4 compases repetido entero una 4.ª más arriba (lógica de ritornello).
- **Disonancia con función**: 7.ª disminuida sobre un pedal en corcheas, sexta napolitana antes de la cadencia, cadencia frigia (iv6–V) al final de un período.
- **Ornamentación escrita irregular**: no se repite igual de un compás a otro.
- **Mezcla modal** súbita: mayor → menor homónimo durante un compás.

## 3. Cómo componer para que no suene a pastiche

1. **Empieza por el bajo como línea con vida propia**, no por un esqueleto en rejilla. Dale al menos tres texturas distintas (pedal, caminar, bassetto o silencio) y una salida de octava en las cadencias.
2. **Escribe la disonancia en el tiempo**: al menos una cadena de retardos (7–6 sobre bajo que baja por grados; 4–3 en las cadencias) y apoyaturas en las notas largas del clímax. Sin exagerar: el corpus da ~1 retardo cada 8 compases medido por la herramienta, aunque el oído percibe más.
3. **Varía la disminución por frase** (`disminucion.md`), y escribe trinos en las cadencias.
4. **Un gesto propio por sección**: mezcla modal, *accompagnato*, pausa, eco. No pongas en fila los esquemas del manual.
5. **Registros de época**: bajo ≥ do2; el solo termina en su registro cantable.
6. **Pasa el falsificador** antes de la crítica: `falsificador.py montar` + 5–6 jueces nuevos. Éxito: acierto ≤ 60 %.

## Ronda 3: la Romanza en sol (Dvořák), 80 % detectada

| Delator | Por qué delata | Remedio |
|---|---|---|
| El esqueleto de una sola obra (bajo por grados, una nota por compás, caída de octava) | Fuera de su obra se lee como cliché (el «Canon de Pachelbel»); los jueces lo comparan con *otras* obras del compositor | Imitar el idioma común a varias obras del compositor (`adn/`), no el armazón de una (`modelos/`). Un modelo da el procedimiento, no el esqueleto |
| Un patrón de acompañamiento por sección, idéntico compás a compás | Suena a *loop* de piano new age | Cada 2–4 compases, una inflexión: un cambio a mitad de compás, una nota de paso o un silencio |
| El periodo repetido con solo otro acompañamiento | «Variación de textura, no de idea» | Reelaborar la frase: otra cadencia, otro destino o el tema en el bajo |
| Cambio de modo en bloque con un bucle de acordes mayores por grados | «Cambio de color de banda sonora» | Preparar el cambio con un pivote (dominante común o iv prestado antes) y conducir por semitono |
| Diatonismo «bonito» sin cromatismo funcional | El romántico tardío piensa por semitonos en el bajo y en la melodía | Dominantes secundarias, 7.ª disminuida, bordadura cromática, sexta aumentada hacia V |
| Sin ornamento ni grupos irregulares | «Ningún imitador mete grupos irregulares»: los jueces lo leen como prueba de autenticidad | Un floreo irregular (quintillo, seisillo) en el punto de impulso, no como adorno |

## Ronda 4: la Romanza v2, 60 % (en el límite): el péndulo

Al corregir «demasiado simple» (v1: diatónica y cuadrada) la v2 cayó en el extremo contrario: el **catálogo**. Los jueces que acertaron no encontraron errores de gramática. La reconocieron por exceso de oficio:

| Delator | Remedio |
|---|---|
| Cada compás estrena un recurso cromático (iv prestado, 7.ª disminuida, lamento, sexta alemana, rota a ♭VI) y algunos se repiten | Un **color central** que se desarrolla (p. ej. el iv prestado: insinuado, luego pleno, luego recordado) y como mucho uno o dos recursos de apoyo |
| La célula del motivo entra siempre igual (mismo silencio, mismo puntillo, mismo lugar del compás) | Variar la **entrada** del motivo: en tiempo fuerte, aumentado o con otra anacrusa |
| Ritmo armónico siempre regular | Alternar pedales largos (2–4 compases con el color en la melodía) con cambios rápidos cerca de las cadencias |
| Repetición escondida a toda costa | Los auténticos repiten literalmente sin miedo («canción estrófica»): lo que delata es la repetición *mecánica del acompañamiento*, no la de la melodía |

Regla práctica: tras escribir, contar los recursos «de color» por cada 8 compases. Más de 2 suena a catálogo; 0 suena a pastiche plano.

## Ronda 5: el oído del usuario (escucha a ciegas H8, 14-12-2026)

Seis piezas completas: las tres imitaciones y sus tres modelos. El usuario no es músico.
Acertó 3 de 5 piezas no reconocidas, y se confirmó el orden del falsificador:

| Imitación | Falsificador | Oído del usuario |
|---|---|---|
| Arioso en re (Bach) | 50 % | **la tomó por auténtica**: «cambiaba más», «esa creatividad que hacía diferente» |
| Romanza en sol (Dvořák) | 60 % | detectada, nota 3 |
| Largo en do (Vivaldi) | 60 % | detectada, nota 3 |

De la Romanza y el Largo dijo que «eran parecidas en la forma que estaban hechas» y que «les
faltaba algo original». Imitan a dos compositores distintos y aun así se oye la misma mano.

**Hipótesis:**
- **El arioso** se rehízo desde el bajo. Primero un esqueleto de notas largas, después la
  disminución (`disminucion.md`), y la armonía salió de la línea.
- **La Romanza y el Largo** se escribieron desde el plan armónico: un cifrado por compás y la
  melodía encima. Después, la crítica añadió color en cada ronda, y eso los llevó al catálogo
  (ronda 4).
- Los jueces del Largo dijeron lo mismo con otras palabras: «armonía primero y línea después».

**Regla:**
- En el modo modelo, la línea va antes que el acorde.
- Una obra no debe compartir con las anteriores la manera de hacer: frases, cadencias y cómo
  vuelve el tema.
- La variación continua de la línea (que «cambie») es lo que este oyente lee como autenticidad.

## Rondas 6–12 (14-12-2026): el Largo pasa (40 %) y la Romanza baja de 80 % a 60 %

Para las rondas el falsificador **transporta la obra propia** a la tonalidad de cada auténtica, o a su relativa. Así los jueces no la reconocen por la tonalidad, que figura en CLAUDE.md.

| Versión | Falsificador | Qué cambió |
|---|---|---|
| Largo v4 → v5 | 100 % → **40 %** | Fuera el catálogo. Motor de corcheas constante en el bajo, melodía que no dobla el bajo, figuración idiomática del chelo, cadencia con anticipación |
| Largo v6 (crítica 3) | 75 % (4 pares) | Quitó errores objetivos, pero el **ritmo lombardo** que pidió la crítica se leyó como «inverosímil, calculado». Deshecho |
| Romanza v3–v6 | 80 % (×4) | Mejor armonía romántica, después color folclórico y bordón: **ningún cambio de vocabulario movió la aguja** |
| Romanza v7 | **60 %** | El tema pentatónico de la v6 con bajo funcional, discante del violín en A2 y el bordón solo donde tiene función |

**Lecciones**:
1. **La identidad está en la línea, no en el vocabulario.**
   - Los jueces engañados por la v7 elogiaron que una sola célula se transforme, que la segunda estrofa traiga una melodía nueva y más aguda sobre el mismo bajo, y el color modal integrado en la línea.
   - Ni la armonía romántica de la v5 ni el folclore de la v6 bastaron.
2. **El color de estilo es condimento.** La pentatónica y el ♭VII «como sistema» se leen como «tópico Dvořák», «folk-pop». Basta un rasgo modal por sección.
3. **El bajo, ni metrónomo ni cifrado.**
   - Dos extremos delatan: la tónica en los tiempos 1 y 3 con silencios, y las blancas de raíz en bucle (I–vi–IV–ii).
   - Lo auténtico es el bajo funcional con inversiones y el pedal solo donde tiene función (introducción, coda, dominante antes de la vuelta).
   - `huella.py` lo mide: hacemos un 21 % de acordes invertidos, frente a ~43 % en Dvořák.
4. **El falsificador solo ve melodía y bajo.** Si el tema pasa al tenor y el violín borda, ese bordado se lee como la melodía. La voz superior necesita entonces una línea propia (un discante), no un arpegio.
5. **El tic rítmico.** La negra con puntillo y corchea en casi todas las frases delata a la mano, de la v3 a la v7. Hay que variar la entrada y el ritmo de la célula.
6. **Barroco: un motor constante.** Una textura por compás suena a «muestrario». Lo auténtico es el tamburo de corcheas en todo el solo y el cambio de textura solo en el eco y en la cadenza.
7. **Crítica frente a falsificador.**
   - Las mejoras de la rúbrica pueden empeorar la autenticidad.
   - Los errores objetivos se corrigen siempre.
   - Un cambio de estilo (ritmo, figura, recurso) solo se acepta si un autor de la época lo escribiría, y después hay que volver a pasar el falsificador.
8. **El registro del bajo**: ≥ do1 en el piano. Con el transporte del falsificador, un si♭0 cae por debajo del la0 y los jueces lo señalan.

### Rondas 8–9 de la Romanza (v8 80 %, v9 100 %): lo que empeora

- **Lo que la crítica añade como «impulso» o «preparación»** se lee como un recurso añadido por plan, y lo delata:
  - los arpegios de la m.i. antes de la cima (v8);
  - el ritmo lombardo en el Largo v6.
- **Un acompañamiento que repite idéntica una plantilla** durante toda una sección (octavas quebradas raíz–quinta, v9) es un delator, aunque sea idiomático.
- **El falsificador ve la melodía y el nombre de la nota del bajo, sin el acorde.** Las inversiones en blancas se leen como «coral de fundamentales». Lo que los jueces leen como auténtico es un bajo con ritmo propio: saltos de la mano izquierda del bajo al acorde, notas de paso, pedal con figura.
- **Ruido:** con 5 jueces, un juez son 20 puntos. Entre 60 y 80 % no hay diferencia clara; entre 60 y 100 %, sí. Si dos versiones quedan a un juez de distancia, decide la escucha del usuario.

### Escucha a ciegas `h8b` (14-12-2026): con el oído, ya no se distinguen

El kit tenía el Largo v6, la Romanza v10 y sus modelos no oídos (RV 310; op. 75 n.º 4).
- **Grupo:** el usuario llamó imitación a las cuatro y acertó 2 de 4, lo que da el azar.
- **Nota:** las imitaciones sacaron 3,0 de media frente a 2,5 de los modelos. La pieza más baja (2,
  «repetitiva») fue el Dvořák auténtico; la favorita, el Largo imitado.

Las dos imitaciones salen del método de este fichero:
- la línea primero;
- el colorido como condimento;
- quitar lo que se añade por plan.

El oyente no las separa del modelo, aunque los jueces del falsificador aún aciertan el 60–75 %.
El falsificador lee la partitura y es más severo que el oído. Úsalo para guiar la revisión, no como
veredicto final.
