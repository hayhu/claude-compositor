# Beethoven: Sonata «Patética» op. 13, III. Rondo

> Fuente: `repertorio/corpus/beethoven-patetica-rondo.ly` (Mutopia, ed. Winterberger) · corpus: `beethoven-patetica-rondo` · leída el 14-12-2026 (segunda pasada, revisada)

## 1. Identidad

- **Autor y obra**: Ludwig van Beethoven, Sonata para piano n.º 8 op. 13 «Patética» (1798), III. Rondo: Allegro. Obra completa.
- **Plantilla**: piano solo.
- **Carácter**: rápido y agitado, pero cantabile: el estribillo es una melodía legato en *p* sobre corcheas que no se paran.
- **Tempo y compás**: Allegro, 2/2; blanca = 108 es el tempo del MIDI de la fuente, no de Beethoven.
- **Duración**: 210 compases, unos 3 min 50 s. Sin repeticiones.
- **Forma**: rondó-sonata, A B A C A B′ A + coda. B va a mi bemol la primera vez y a do mayor la segunda.
- **Numeración**: el texto mete la anacrusa (sol4–do5–re5, tres corcheas picadas) en el c. 1; desde el c. 2 coincide con la partitura. El texto omite las apoyaturas del tema (c. 2, 3, 5, 6) y el trino de c. 16; están en el `.ly`.

## 2. Mapa

| Sección | Compases | Función | Tonalidad | Qué es |
|---|---|---|---|---|
| A | 1–17 | inicio, apretado | do m | Periodo de 4 + 4 y ampliación (9–17) que sube la cima a do6 y cadencia en *f* |
| Transición | 18–25 | suelta | fa m → Mi♭ | Dos bloques iguales en secuencia, un tono abajo; el segundo desemboca en B |
| B | 25–43 | medio, apretado | Mi♭ | Tema *dolce* (25–32), giros sobre la dominante (33–36), tema conclusivo en tresillos (37–43) |
| Codetta y retransición 1 | 44–61 | suelta | Mi♭ → V de do | Acordes picados (44–51), el tresillo baja al bajo (51–57), la puerta *ff* (58–61) |
| A | 62–78 | regreso, apretado | do m | Literal, con la textura (un *cresc.* en c. 73 y la salida de c. 78) |
| C | 79–106 | medio, apretado | La♭ → fa m | Episodio en blancas a dos voces sobre un solo bajo por quintas; escala *f* final |
| Retransición 2 | 107–120 | suelta, el clímax | pedal de sol | 14 c. de dominante que suben por octavas, *ff*, y la misma puerta (117–120 = 58–61) |
| A | 121–128 | regreso, comprimido | do m | Solo el periodo |
| Transición | 129–133 | suelta | do m → fa m → V | El arranque de la ampliación, en el bajo, bajo arpegios disminuidos |
| B′ | 134–153 | medio | Do | B en el tono mayor, sin color menor; 20 c. frente a 19 |
| Codetta y retransición 3 | 153–170 | suelta, *calando* | Do → do m → V | Los acordes de la codetta en mayor y luego en menor; una línea sola que baja por semitonos |
| A | 171–181 | regreso, variado | do m | 1–7 literales; la repetición del consecuente, en corcheas, elide con la coda |
| Coda | 182–210 | final | do m (con re♭ y la♭) | Pedal interior de do, cadencias cada vez más cortas, napolitana, la cabeza en la♭, la escala de la puerta |

A suena cinco veces (1, 62, 121, 171, 203). Fuera de do (menor, mayor o su dominante) solo hay unos
68 compases (transición y B, C y los cuatro de la♭ del final), el 32 %. **Por qué así**: el estribillo
vuelve siempre en la tónica, así que la forma se mide por lo que dura cada regreso y por cómo se le
espera. Beethoven gasta la variedad en las esperas (tres retransiciones distintas) y en los recortes
del estribillo, no en tonalidades nuevas.

## 3. El tema

- **Frase y ritmo armónico**: periodo de 4 + 4. El antecedente casi no mueve el bajo: do en c. 1–2,
  una voz interior que baja en c. 3 y sol en c. 4. El consecuente cambia de acorde cada medio compás
  desde c. 6: séptima disminuida (c. 5), i⁶, sexta aumentada (la♭–fa♯), i⁶₄–V, i. **Por qué**: la misma
  melodía corta llega con más empuje porque el ritmo armónico se dobla antes de la cadencia; y un
  estribillo que va a sonar cinco veces necesita una armonía que no se gaste. Esa sexta aumentada es,
  además, la cadencia de toda la obra (c. 185, 206–210).
- **La semicadencia por movimiento contrario (c. 3–4)**: la melodía sube por grados a sol5 mientras la
  voz interior de la izquierda baja do4–si3–la♭3–sol3 bajo un sol4 repetido. La llegada a la dominante
  tiene dirección sin que el bajo real se mueva.
- **Célula**: tres corcheas picadas que suben (sol–do–re) y caen en una nota con puntillo, legato
  (mi♭5–fa–re–mi♭). El picado empuja y el legato canta en el mismo compás: es la mezcla de agitación y
  canto que define el carácter.
- **Cimas que suben por grados**: la♭5 (c. 5 y 9) es la cima del periodo y es una disonancia, la séptima
  del acorde disminuido, que entra por una apoyatura doble (fa–sol) y cae un tritono a re5. La
  ampliación sube a si♭5 (c. 12) y do6 (c. 14), y do6 corona el acorde final (c. 17). **Por qué se
  amplía la frase**: el periodo cierra en *p* con una negra y silencio (c. 8); repetir el consecuente en
  octavas, con el bajo una octava más grave (9–11), le da el peso que le falta, y la desviación de c. 12
  le da una cima más alta, ganada paso a paso, y la primera *f* de la obra (16–17, con trino).
- **El c. 12, la bisagra**: la melodía llega a do5 como en c. 8, pero en el tiempo 3 el bajo pone mi♮3 y la
  melodía salta a si♭5: la tónica se vuelve V⁷ de fa menor. La cadencia se cumple y se anula en el mismo
  compás, y la frase sigue (12–15, 2 + 2, el segundo bloque un tono más alto). Este giro se oirá tres
  veces más (c. 18, 129–132, 182).
- **Bajo**: corcheas continuas en arpegio en todo el tema; por eso cada parada (c. 8, 17, 78) suena a
  puntuación.

## 4. Qué vuelve y cómo

Los regresos del estribillo **menguan**: 17, 17, 8, 11 y 4 compases. Cada recorte quita lo que el
contexto ya no necesita y lo convierte en movimiento.

| Regreso | Compases | Clase | Qué cambia y por qué |
|---|---|---|---|
| A2 | 62–78 | literal, con la textura | Nada, salvo la salida (c. 78, §5). La segunda vez tiene que ser literal: es la que fija el estribillo entero para que los recortes posteriores se noten |
| A3 | 121–128 | comprimido | Solo el periodo: tras la espera más larga basta la cadencia de c. 128. La ampliación no se pierde: su arranque (c. 9–10, la♭–re–mi♭–fa, sol–do) suena en el bajo en 129–130 y se hace transición hacia fa menor, como c. 12–13 |
| B′ | 134–153 | transportado y reescrito | A do mayor, sin la mezcla con el menor de c. 30–32 (sol♭, do♭): con la vuelta al menor tan cerca, el mayor tiene que sonar limpio. Los giros de dominante (33–36) se cambian por el tema conclusivo sobre sol (143–146), que así suena dos veces, en V y en I, como sujeto y respuesta. Un compás más (140–142 por 31–32) |
| A4 | 171–181 | variado | Entra sin anacrusa, con el acorde en el tiempo 1. 171–177 literales; c. 178 llena con corcheas el silencio de c. 8, y 179–181 son la repetición del consecuente (c. 9–11) disuelta en corcheas que giran alrededor de sus notas, sobre los mismos bajos, hasta la coda |
| A5 | 203–206 | fragmento, en otro tono | Solo la cabeza en la♭ mayor, *p*, sobre una tónica tenida; otra vez una octava arriba, *decresc.* El estribillo reducido a un recuerdo |
| Puerta | 117–120 | literal | Los cuatro compases de 58–61, nota a nota |

## 5. Costuras

- **c. 17 → 18–25**: la tónica de c. 17 se convierte en un acorde *fp* de do mayor con si♭ en el bajo: la
  maniobra de c. 12. **Por qué**: lo que en c. 12 era un color dentro del tema ahora es la salida, y el
  oído ya conoce el giro. Siguen dos bloques iguales (V⁴₂, arpegio que sube, arpegio o escala que baja,
  llegada: 18–21 en fa menor, 22–25 en mi bemol) con el bajo bajando por grados (si♭1–la♭1, la♭1–sol1).
  La secuencia modula sin un acorde de transición, y la llegada del segundo bloque es la primera nota de
  B (sol4, c. 25), igual que la del primero era la♭4 (c. 21): B no empieza tras la transición, es su
  resolución.
- **c. 24 → 25**: la escala de c. 24 es la de c. 13; B empieza con el ritmo de c. 12 (nota corta, nota
  larga sincopada) y la escala al revés, hacia arriba (c. 26). El segundo tema es la ampliación del
  primero invertida: contraste de dirección, unidad de material.
- **c. 30–33**: la segunda frase de B toma sol♭ y do♭ (mezcla con mi bemol menor) y, en lugar de
  cadenciar, la sexta aumentada sobre do♭ abre la dominante en *p*: la misma sexta del estribillo,
  sobre el sexto grado rebajado del tono nuevo. B no cadencia hasta c. 37, elidida con el conclusivo.
- **Retransición 1 (51–58)**: el tema conclusivo pasa a la izquierda (51–52) y luego al grave con *sf*
  (54–55). El si♮ que llevará a do ya ha sonado dos veces como nota de paso (c. 49 con *sf*, c. 53); en
  c. 56 sustituye al si♭ en la misma figura y se vuelve sensible. **Por qué**: el oído oye el cambio de
  tono dentro de la célula que lleva seis compases oyendo, no en un acorde puesto para modular. El
  la♭2 se mantiene bajo la séptima disminuida (57) y cae a sol1 en c. 58.
- **La puerta (58–61)**: fa6 *ff* sobre V⁷, escala de do menor armónico que acelera (tresillos,
  quintillo) y cae hasta si3, si3 tenido con *sf* y calderón, y la anacrusa en *p*. **Por qué se queda en
  la sensible y no en sol**: la sensible tenida seis tiempos tira hacia do sin resolver, y la resolución
  cae dentro de la anacrusa (sol4–do5). La caída del agudo al centro vacía el registro para que el
  tema, que vive entre sol4 y la♭5, entre limpio.
- **c. 78 → 79**: sin puente. La izquierda sola, en *p*, toca la♭–do–mi♭ en las tres últimas corcheas de
  c. 78: el sitio y el ritmo exactos de la anacrusa del tema. El oyente espera otra vez el estribillo y
  recibe un acorde nuevo con su gesto de entrada; do y mi♭ son comunes a los dos acordes, y la armonía no
  tiene que trabajar.
- **c. 103–107**: el episodio acaba con su propio bajo. La♭–re♭–sol–do–fa (el de c. 79–81) vuelve bajo una
  escala *f* de cuatro compases, pero se detiene en fa, toca fa1 (la única vez de la obra) y sube por
  semitono, fa♯1 → sol1, en lugar de seguir a si♭. Un solo cambio convierte el bajo del episodio en el
  camino a casa.
- **Retransición 2 (107–120)**: la derecha alterna V e i⁶₄: la tónica suena sin bajo propio y el oído no
  puede descansar. Las dos manos suben una octava cada dos compases (sol2 → sol5), *ff* en 111; en 113–116
  la derecha recorre sol, si, re, fa con su bordadura inferior mientras el bajo baja de sol3 a sol1:
  movimiento contrario que abre el registro hasta sol1–fa6. El fa6 de la puerta es aquí la meta de una
  subida de diez compases; en c. 58 llegaba de un salto. La misma puerta, más preparada.
- **c. 128 → 134**: la izquierda sigue subiendo desde la cadencia y canta c. 9–10 en el bajo, en una
  secuencia que sube una cuarta (do menor → fa menor) bajo séptimas disminuidas de la derecha; c. 133,
  sexta aumentada, y B′.
- **Retransición 3 (153–170)**: los acordes de la codetta, en do mayor y una octava más abajo la segunda
  vez (154 → 158). En c. 159 la misma figura pasa a do menor: el modo vuelve antes que el tema. La voz de
  arriba sube sol4–si♭4–re5–sol5, dos compases cada nota, sobre do menor, mi bemol y la dominante; en
  167–170, *calando*, la izquierda calla y arriba baja la♭5–sol5–fa♯5–fa5, con una voz interior que
  repite la♯4–si4–re5. Fa5, la séptima de V, resuelve en el mi♭5 con que empieza el tema (c. 171) y si4
  sube a do5. **Por qué el tema entra sin anacrusa**: la línea ya es la anacrusa; el estribillo llega como
  resolución de una disonancia, no como entrada.
- **c. 197 → 203**: la puerta por tercera vez, torcida (§7).

## 6. Tensión y cima

- **Tres picos *ff***, todos sobre dominantes: c. 58 (28 %), 111–117 (53–56 %) y 198 (94 %). Hay *ff* en
  185 y 208 como golpes de cadencia.
- **El clímax es la retransición 2** (103–120, 18 c., unos 20 s). Lo construyen la duración y todos los
  ejes a la vez: registro (el bajo toca fondo en fa1, las dos manos suben juntas y al final se separan),
  dinámica (*f*, *cresc.*, *ff*), armonía (14 c. de dominante sin resolver) y ritmo (corcheas →
  semicorcheas → tresillos → la escala que acelera).
- **El techo no se reserva; el suelo sí**: fa6 suena en c. 35–36, 58, 99, 116–117, 132–133, 135–140,
  183–185, 198–199 y 209 (probablemente el techo del teclado de cinco octavas de la época, fa1–fa6; es una
  suposición histórica, no está en la partitura). Fa1 suena una sola vez, en c. 105–106, en el umbral del
  clímax. **Por qué**: la cima de esta obra no es una nota sino una espera; lo que se guarda es el fondo
  del teclado, para que el clímax empiece desde abajo.
- **Por qué el clímax está en el centro y no al final**: lo que sigue (A3, B′) está en la tónica y en su
  modo mayor; la obra resuelve su tensión tonal hacia el 57 % y dedica el último tercio a acortar las
  llegadas. La intensidad del final es de ritmo de cadencias, no de dominante.

## 7. Final

- **Coda (182–210, 14 %)**: entra elidida con A4. Su primer compás es el c. 12: la izquierda bate do–si–
  do–si♭ con un do4 repetido en medio y la tónica se vuelve dominante de fa. Encima, el tresillo del tema
  conclusivo con *sf* en fa6. La coda empieza con la ampliación del estribillo y el motivo del segundo
  tema superpuestos; por eso no suena a añadido.
- **Cadencias cada vez más cortas**: c. 185, la fórmula del consecuente (sexta aumentada, i⁶₄, V, i) en un
  compás *ff*; 189–192, una cuña en *p cresc.*: el bajo baja la♭–sol–fa♯–fa–mi♭ mientras arriba sube
  fa–sol–la–si–do–re; 193–197, i | ii∅–V alternados, un compás cada uno, con *sf*. **Por qué**: después de
  cinco estribillos no hace falta un tema nuevo; la sensación de final se fabrica comprimiendo la
  cadencia.
- **La napolitana como nota cambiada (198)**: el patrón de 193–197 alterna do5 y re5 al comienzo de cada
  compás; la tercera vez que toca re5 suena re♭5 sobre el acorde de re♭, y el fa5 *sf* sube a fa6 *ff*. Es
  la puerta (fa6 tenido, escala que acelera, nota grave tenida con calderón), pero sobre re♭ → mi♭⁷: la
  napolitana de do se oye como cuarto grado de la♭.
- **A5 (203–206)**: la cabeza del tema en la♭, *p* y luego *pp*; el re♭3 tenido de la puerta pasa al do4
  con que empieza la cabeza, la misma costura de c. 61 y c. 170.
- **El cierre (206–210)**: el la♭ del bajo se queda y se hace sexta aumentada (con fa♯, c. 207), i⁶₄, y la
  escala de la puerta, *ff*, de fa6 a si4, que esta vez resuelve en do5 (c. 210): un tiempo y silencio con
  calderón. La sensible que se quedó colgada en c. 60–61 y 119–120 resuelve en el último compás.
- **Rimas con el comienzo**: la sexta aumentada de c. 6, la maniobra de c. 12, la puerta y la cabeza.
  Ningún material nuevo.

## 8. La mano izquierda

- **Arpegio de corcheas** (estribillo, unos 45 c.): el motor del tema; no se para nunca bajo la melodía.
  En 9–11 baja una octava para dar peso a la repetición.
- **Octavas graves de bloque** (18–24): el bajo es la línea de la transición.
- **Bajo batido con pedal interior** (25–32): el si♭3 repetido sostiene la dominante dentro de la tónica de
  B. Es la técnica del sol4 de c. 3, y vuelve con do4 en la coda (182–188): la misma manera de acompañar
  en los dos temas y en el final hace que suenen a la misma obra.
- **Socio en el conclusivo** (37–42, 51–56): contesta el tresillo un tiempo después; en 51–56 se queda con
  el motivo y lo lleva al grave.
- **Voz real en C** (79–106): dos voces iguales en blancas que se desfasan y se imitan (§13); en 99–102
  corre en corcheas desde la♭5 bajo el tema en el agudo.
- **Bajo cantado** (129–132): la ampliación del tema, en la izquierda.
- **Cuándo calla**: 167–169, el único silencio largo, para que la línea sola de la derecha suene como una
  pregunta.
- Socio en total: unos 50 compases, una cuarta parte. Cuando la izquierda canta, la derecha arpegia o
  contesta: nunca compiten.

## 9. Tres trucos de oficio

1. **Una puerta fija, usada con tres sentidos.** El gesto de c. 58–61 (agudo *ff* tenido, escala que cae,
   sensible tenida con calderón, anacrusa en *p*) abre A2 y, literal pero mejor preparado, A3 (117–120).
   En la coda cae sobre la napolitana y abre la♭ (198–202); al final, su escala resuelve en do (209–210).
   Técnica: fijar un gesto de regreso; en la última vez, desviarlo y usar su cola como cadencia.
2. **Regresos que menguan, y lo recortado cambia de voz.** 17 → 17 → 8 → 11 → 4. La ampliación que A3
   suprime reaparece en el bajo como transición (129–130); el consecuente de A4 se disuelve en corcheas y
   elide con la coda (178–182); A5 es la cabeza en otro tono. Técnica: tras el segundo regreso, recortar
   siempre y reutilizar lo recortado como movimiento.
3. **Tres esperas distintas sobre la misma dominante.** Corta y *ff* (54–61), larga y en crescendo de
   registro (107–120), callada y sin bajo, con una línea que resuelve en la primera nota del tema
   (159–170). Técnica: graduar la espera para que el mismo regreso signifique otra cosa cada vez.

Dos más: **modular o desviar cambiando una sola nota de un patrón conocido** (si♭ → si♮, c. 56; re → re♭,
c. 198) y **sacar el segundo tema de la ampliación del primero** (c. 12–13 → 25–26).

## 10. Por qué es redonda

El estribillo es corto, cantable y rico (séptima disminuida y sexta aumentada en ocho compases), así que
aguanta cinco regresos; cada regreso es más breve y cada espera distinta, y la obra acelera hacia el
final sin cambiar de tempo. El clímax es una dominante de 14 compases en el centro, y lo único que la
obra se guarda es el fondo del teclado. Casi todo sale del tema: B de su ampliación, la transición y la
coda de su c. 12, la cadencia final de su c. 6. La coda solo recoge lo oído y le da a la sensible de la
puerta la resolución que se le había negado.

## 11. Preguntas de discriminación

1. **En c. 198 el patrón sigue normal (re5, ii∅–V) y la puerta cae sobre sol, como en c. 58 y 117; la
   cabeza del tema suena en do menor.** El oyente ha aprendido dos veces que esa puerta trae el estribillo
   entero; cuatro compases de tema en do sonarían a regreso cortado, a error. En la♭, *p* y sobre una
   tónica tenida son un recuerdo, y el la♭ sirve de bajo a la sexta aumentada final (206–207). *Eje:
   llegadas y forma. Seguro.*
2. **La retransición 3 acaba con la izquierda en la dominante y la anacrusa de siempre (sol4–do5–re5), y el
   tema entra con su primera nota sola, como en c. 61–62.** Las tres esperas serían de la misma clase; se
   pierden el *calando* solo y la costura invisible (fa5 → mi♭5), y el cuarto estribillo sonaría a otro
   regreso más. Es lo que haría un compositor correcto «para que se reconozca el tema». *Eje: costura.
   Probable: suena bien; el regreso pasa de resolución a entrada.*
3. **A3 (121) vuelve entero, con su ampliación de 9 c., y luego la transición de 18–24 transportada.** La
   ampliación se oiría tres veces literal, los regresos dejarían de menguar, el regreso que sigue a la
   espera más larga sería el más largo y la transición de c. 129 (esa misma ampliación en el bajo)
   quedaría redundante. *Eje: forma y repetición. Probable: el error es de proporción; se nota como
   «larga», no como fallo.*

## 12. Lo bueno frente a lo correcto

| Compás | Qué hace Beethoven | Lo correcto pero mediocre | Por qué es mejor |
|---|---|---|---|
| 9–17 | Repite el consecuente en octavas y en c. 12 convierte la cadencia en V⁷ de fa para subir la cima a do6 | Cerrar el estribillo en c. 8, o repetir el periodo una octava arriba | Peso, una cima más alta ganada por grados y la primera *f*; el giro de c. 12 se reutiliza tres veces |
| 18–25 | La transición empieza con la maniobra de c. 12 y son dos bloques iguales un tono abajo; la llegada del segundo es la primera nota de B | Un puente con escalas sobre la dominante de mi bemol y B tras una pausa | El oído ya conoce el giro; modula sin acorde de modulación y B empieza como resolución |
| 56 | El si♮ que modula ya sonó como nota de paso (49, 53) y entra en la misma figura | Cadencia en mi bemol y un acorde de sol⁷ de repente | La modulación nace dentro de la célula; el oído no nota la costura |
| 60–61 | La puerta se queda en la sensible (si3), con calderón | Calderón sobre el acorde de sol, o enlace directo V–i | La sensible tenida tira más que la fundamental, y la resolución cae dentro de la anacrusa |
| 79–106 | Episodio en blancas sobre un solo bajo por quintas, con las voces cada vez más desfasadas, que acaba desviando ese bajo a fa♯ → sol | Una melodía nueva en la♭ con el arpegio de corcheas del estribillo, cadencia y una retransición aparte | Contraste de ritmo y textura en una obra de corcheas; crece de una idea y el mismo bajo es el camino a casa |
| 121–133 | A3 solo trae el periodo; su ampliación pasa al bajo y modula | El estribillo entero y la transición de 18–24 transportada | Tras la espera más larga, el regreso más corto; lo quitado cambia de voz y de función |
| 159–171 | Tercera espera *calando*, sin bajo; su línea cromática resuelve en la primera nota del tema | La puerta de 58–61 *ff* por tercera vez | Tres esperas distintas para el mismo regreso; la línea es la anacrusa |
| 198 | La napolitana entra como un re convertido en re♭ dentro de un patrón repetido | Un acorde napolitano *ff* aislado y la cadencia final | El oído espera re por dos repeticiones; la sorpresa ocurre en el sitio conocido y abre el recuerdo en la♭ |

## 13. Lo que solo se ve leyendo despacio

- **La coda empieza con el c. 12, nota a nota.** La izquierda de c. 182 es la de c. 12 (do3–do4–si3–do4–
  …–sol3–do4) con si♭3 donde c. 12 tenía mi3; el mi♮ pasa a la derecha (el tresillo do6–re6–mi6). El
  gesto que en el tema convertía la cadencia en salida abre la coda.
- **La♭ → sol es el gesto de la obra**: arriba en el tema (la♭5 → sol5, c. 5–6), en el bajo de la sexta
  aumentada (c. 6 → 7), en el bajo de la retransición 1 (la♭2 → sol1, c. 56–58), arriba en la retransición
  3 (167–168) y en el cierre (bajo la♭ → sol, c. 206–208).
- **La línea de la retransición 3 es el bajo de la coda.** Arriba en 167–171: la♭5–sol5–fa♯5–fa5–mi♭5.
  Bajo de la cuña de 189–191: la♭2–sol2–fa♯2–fa2–mi♭2. La misma línea, tres octavas abajo, ahora contra
  una voz que sube.
- **Cada regreso resuelve la última nota de la espera en la primera del tema**: si3 → do5 (dentro de la
  anacrusa, c. 61), fa5 → mi♭5 (c. 170–171), re♭3 → do4 (c. 202–203). Por eso los regresos sin anacrusa no
  suenan bruscos. Y la puerta por fin resuelve su propia sensible en c. 209–210. Su marco (fa6 → si3) es,
  además, el otro tritono del acorde disminuido del tema: en c. 5 la melodía cae la♭5 → re5 sobre
  si–re–fa–la♭.
- **El episodio C es una sola línea, cada vez más desfasada.** En 79–82 la melodía (do–fa, si♭–mi♭,
  la♭–re♭) va con el bajo por quintas en terceras y décimas, a tempo. En 83–86 entra un tiempo tarde y
  forma retardos. En 87–90 la derecha va a tiempo y la izquierda la imita una negra después, en terceras;
  en 91–94, al revés. Sus salidas son el mismo gesto cromático: re♭–re–mi♭ hacia la dominante de la♭
  (c. 82, 86, 90) y fa–fa♯–sol hacia la de do (106–107).
- **La segunda mitad del tema *dolce* vuelve por el mismo camino.** c. 29 es c. 27 una octava abajo,
  c. 30 es c. 26 con sol♭, c. 31 tiene el ritmo de c. 25: los compases de la subida, en orden inverso,
  para volver a subir, ahora hasta mi♭6 (c. 32).
- **La bordadura de c. 2 (do5–si4–do5–re5) está en todas partes**: si♭5–la5–si♭5 en los giros de B (33),
  sol–fa♯–sol, si–la♯–si, re–do♯–re, fa–mi–fa en los tresillos del clímax (113–116), la♯4–si4 en la
  retransición 3, y las corcheas de A4 (179–181) son la melodía de c. 9–11 rodeada de esa bordadura.
- **El suelo se toca una vez**: fa1 solo en 105–106, el umbral del clímax; el techo fa6, en cambio, suena
  en casi todas las secciones (§6).
