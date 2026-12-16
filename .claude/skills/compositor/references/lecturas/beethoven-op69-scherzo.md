# Beethoven: Sonata para violonchelo op. 69, II. Scherzo – Trio – Scherzo

> Fuente: `repertorio/corpus/beethoven-op69-scherzo.ly` · corpus: `beethoven-op69-scherzo` · mapa: `anatomia.py mapa beethoven-op69-scherzo` · leída el 14-12-2026 (segunda pasada, en profundidad)

## 1. Identidad

- **Autor y obra**: Ludwig van Beethoven, Sonata para violonchelo y piano n.º 3 en la mayor op. 69,
  segundo movimiento, Scherzo: Allegro molto.
- **Plantilla**: violonchelo y piano, de cámara: el piano no acompaña, comparte.
- **Carácter**: scherzo nervioso y a contratiempo, casi siempre en *p* con golpes *f*; el Trio,
  *dolce* y *sempre p*, rústico, sobre un bordón. Nunca *ff*.
- **Tempo y compás**: Allegro molto, blanca con puntillo = 100 (♩ = 300), 3/4, a un tiempo por
  compás (0,6 s cada uno).
- **Duración**: 305 compases, unos 3 min (Scherzo 109 c., 65 s; Trio 87 c., 52 s).
- **Tonalidad**: la menor; el Trio, en la mayor.
- **Fragmento**. El corpus tiene Scherzo (1–109), Trio (110–196) y Scherzo (197–305); faltan la
  segunda vuelta del Trio y la coda (c. 306–519 de la fuente), así que el fragmento acaba en el
  bordón, sin cadencia. Comprobado: los c. 198–305 son, nota por nota, los c. 2–109.
- **Numeración**: el c. 1 del texto une la anacrusa (mi4) y el primer compás; desde ahí coincide con
  la fuente. El texto omite las apoyaturas breves (la de c. 3, do5, está en el `.ly`). Pedal, arco y
  *rubato* no se ven en la partitura.

## 2. Mapa

| Sección | Compases | Función | Tonalidad | Qué es |
|---|---|---|---|---|
| **Scherzo** a | 1–8 | inicio, apretado (1) | la m | El tema en el piano solo, *p*: notas ligadas sobre la barra |
| a′ | 8–16 | inicio, apretado (1) | la m | El tema en el violonchelo, una octava más grave; el piano, acordes en el tiempo 1 |
| Diálogo | 16–24 | inicio, algo suelto (2) | Do → la m | Golpe *f* del piano (la ligadura del tema) y respuesta *p* del chelo (su cadencia), dos veces |
| Transición | 24–30 | transición | → mi m | El tercer golpe no espera respuesta: sube por terceras (fa5 → si5) y llega a Si, V de mi |
| B | 31–43 | medio, suelto (3) | mi m → la m | Chelo en notas largas, que el bajo imita; el piano, octavas que bordan en negras |
| Escalada | 44–50 | medio, suelto (3) | la → Do | Quintas descendentes con la séptima en el bajo, *cresc.*; el piano sube a sol6 |
| Bloque *f* | 51–56 | medio | Do | Arpegios que bajan en octavas; 6/4 – silencio – V7 – silencio |
| Falsa vuelta | 56–66 | desarrollo (4) | Do → la m | La cabeza del tema en do, *p*; se deshace en imitaciones de la bordadura |
| Retransición | 66–81 | transición | pedal de mi | La bordadura sola, un compás cada una; el chelo barre su registro hacia abajo; la anacrusa repetida, *cresc.* |
| Reexposición | 81–93 | regreso y clímax | la m | El tema *f*, chelo y m.d. a la octava, más agudo; 12 c. en vez de 8 |
| Cierre | 93–109 | final (3) | la m | Balanceo i–V, *dim.*; la pareja si–la cae por octavas hasta ser el bordón |
| **Trio** a | 110–117 | inicio, apretado (1) | La | Chelo en sextas, *dolce*, sobre el bordón la1–si1; luego las mismas voces invertidas |
| b | 118–125 | inicio (2) | La | El piano en sextas, *sempre p*; el chelo entra con las voces invertidas |
| a b | 126–141 | repetición | La | Literal (repetición escrita, con la textura) |
| Medio | 142–161 | medio, suelto (3) | Mi (V) → La | El bordón sube a si–do♯ y pasa al chelo; el piano canta a en mi; *f* en 150; escala del chelo que baja |
| a′ b′ | 162–177 | regreso, papeles cambiados | La | El piano canta a y b en octavas; el chelo hace el bordón en corcheas; *f* en 173 |
| Cadencia | 177–184 | final | La | I–IV–I, cuatro veces, *sf* en 178–180 |
| Puerta | 185–196 | transición | La → la m | El bordón se frena; la anacrusa del Scherzo se alterna con él y gana, *pp* |
| **Scherzo** | 197–305 | regreso | la m | Literal |

Scherzo 36 %, Trio 29 %, Scherzo 36 %. El Scherzo es una binaria redondeada sin repeticiones:
exposición (1–30), episodio y escalada (31–56), falsa vuelta y retransición (56–81), reexposición y
cierre (81–109). **Por qué sin repeticiones**: a un compás por segundo largo, la exposición repetida
duraría poco y añadiría poco; Beethoven gasta la longitud en una retransición de 25 compases desde la
falsa vuelta, que es donde el tema se trabaja.

## 3. El tema

- **Frase**: 8 compases (1–8): la subida (1–5) y la bajada (6–8). A este tempo son 5 s: es un motivo
  más que una melodía, y por eso se puede desmontar después (§5, §13).
- **Célula**: una nota atacada en el tercer tiempo, ligada al primero del compás siguiente, y
  silencio en el segundo. La m.i. pone el acorde en el tiempo 1 y desmiente la ligadura; el *sf*
  sobre la4 (c. 1, t. 3) subraya el acento fuera de sitio desde la primera nota. **Por qué**: a
  ♩ = 300 una escala en negras sería un ejercicio; la síncopa convierte una escala que sube en un tema
  con carácter, y el oyente no sabe dónde está el tiempo fuerte hasta que el bajo lo dice.
- **La bordadura (c. 3)**: si4 ligado, apoyatura do5, si4–la4–si4. Es el único compás que no se liga
  sobre la barra: el tema se para a girar sobre una nota. Es la célula que el resto del Scherzo
  trabaja (B, falsa vuelta, retransición, reexposición) y, como nota vecina, el Trio entero (§13).
- **La línea**: mi4 – la4 – si4 – do5 – re5 – mi5, una nota por compás y por grados salvo la cuarta
  inicial. Cima mi5 (c. 5, t. 3, ligada a c. 6) y bajada en *staccato* (re–do–si–la–si–la, c. 6–8):
  la única vez que el tema suelta las ligaduras. Arco de una octava, sencillo porque el interés está
  en el ritmo.
- **La cadencia es lo único a tiempo**: tras cinco compases de un acorde por compás, en c. 7–8 la
  armonía cambia en cada tiempo (la–mi–la, mi–la). **Por qué**: la frase que esquiva el tiempo fuerte
  solo aterriza al final; síncopa para moverse, tiempos para cerrar.
- **Bajo**: i (1–2), V (3), i (4), VII (5), III (6), V–i (7–8). La cima cae sobre Do, no sobre la
  tónica. **Por qué**: el relativo da a la nota más alta un color propio y abre la puerta que usará
  la falsa vuelta (el tema en do, c. 57); ver §13.

## 4. Qué vuelve y cómo

| Regreso | Compases | Clase | Qué cambia y por qué |
|---|---|---|---|
| a′ (chelo) | 8–16 | variado: instrumento y textura | Una octava más grave, para guardar el agudo a la reexposición. El piano da acordes llenos en el tiempo 1 cuya nota superior es la que el chelo tiene ligada (c. 10: la4 sobre el la3 del chelo): la síncopa se oye a la vez sostenida y golpeada |
| Cabeza en do | 57–60 | transportada | Cuatro compases, en do y *p*, en el piano; luego solo fragmentos (§5) |
| Reexposición | 81–93 | variada y alargada | *f*; el chelo en el registro en que el piano presentó el tema (mi4–mi5) y la m.d. una octava más arriba; la m.i., por primera vez en corcheas. Idéntica hasta la cima (82–87 = 1–6); en vez de bajar en *staccato*, vuelve a la bordadura (88), sube otra vez a mi5 (89) y hace una tercera bordadura (92): 12 compases en lugar de 8 |
| Trio a b | 126–141 | literal, con textura | Ninguno |
| Trio a′ b′ | 162–177 | papeles cambiados | El piano canta las sextas en octavas; el chelo, el bordón. 166–169 y 174–176 son las versiones invertidas de 114–117 y 122–124 (terceras en vez de sextas), ahora en el piano solo |
| Scherzo | 197–305 | literal | Ninguno, como manda la forma |

- **Por qué la reexposición no baja.** La bajada *staccato* de c. 6–8 es la relajación del tema. Aquí
  el tema es el clímax, y un clímax que se relaja a los seis compases se gasta. Al cambiar la bajada
  por más ligaduras y bordaduras, la tensión dura hasta c. 93 y la cadencia es ya el cierre.
- **Por qué la falsa vuelta solo dura cuatro compases.** El tema en do engaña («vuelve»), pero se
  para en la bordadura y la reparte (§5). Así la falsa vuelta no compite con la verdadera: la
  prepara.

## 5. Costuras

- **c. 8 y c. 16**: cada frase acaba en el tiempo 2 y la siguiente entra en el 3 (el chelo en c. 8,
  el golpe *f* en c. 16). La ley del tema, el tercer tiempo empuja, gobierna también las uniones;
  no hace falta puente.
- **c. 16–24, el diálogo**: el piano toma la ligadura del tema y la vuelve golpe *f* que cae una
  séptima (fa5 → sol4, 16–17; re5 → mi4, 20–21); el chelo contesta *p* con la cadencia del tema
  (mi–re–do, re–do en 19–20, una tercera arriba; do–si–la, si–la en 23–24, literal). **Por qué**: cada
  instrumento se queda con una mitad del tema, la ligadura o la bajada *staccato*: el diálogo es el
  tema partido en dos. Primera respuesta en do (ii–V–I, 17–19), segunda en la (ii°–V–i, 21–23): do se
  enseña y se retira.
- **c. 24–30, el tercer golpe**: empieza igual que el primero (fa5 → sol4 sobre re menor y Sol), pero
  no espera respuesta: las notas ligadas suben por terceras (mi5, sol5, si5) sobre do, la♯°7, mi menor
  y Si, y el chelo entra *f* reforzando cada tiempo 1. **Por qué**: dos veces se aprende la regla, la
  tercera la rompe; la transición nace del patrón. Y va a mi menor (v), no a do (III): do ya se ha
  enseñado y se guarda para la escalada (51) y la falsa vuelta (57).
- **c. 44–51, la escalada**: bajo la1 – sol1 – fa♯1 – do2 – si1 – fa2 – mi2, un acorde por compás:
  La7/sol → Re/fa♯, Re7/do → Sol/si, Sol7/fa → Do/mi. Cada séptima está en el bajo y baja un grado a la
  tercera del acorde siguiente; entre parejas, el bajo sube un tritono. El chelo liga la fundamental de
  cada séptima (la3, re4, sol4) al compás siguiente, donde ya es la quinta: la síncopa del tema en
  aumentación, de compás entero. Arriba, el piano sube por las sensibles (do♯5–re5, fa♯5–sol5) hasta
  sol6 (c. 49) y cae a si4 para entrar en do (c. 51). **Por qué**: el bajo baja mientras el piano sube
  (cuña), y la modulación es el propio crescendo.
- **c. 53–57**: 6/4 de do (53), compás de silencio (54), V7 (55), silencio salvo la anacrusa *p* del
  piano (56), y el tema en do (57). **Por qué**: el silencio cae donde el oído espera el pulso de la
  cadencia; es la broma del tema (el acento fuera de sitio) llevada a la forma, y la resolución más
  fuerte del Scherzo llega en *p*, con el tema saliendo del vacío como al principio.
- **c. 56–81, retransición por liquidación**: el tema se desmonta en cuatro escalones. Cabeza entera
  (57–60, 4 c.); fragmento de nota ligada + bordadura + paso, alternando chelo y piano cada dos compases
  (60–62 chelo, 62–64 piano, 64–66 chelo; en c. 61, los dos en terceras); bordadura sola, un compás
  cada una, en el piano sobre la pedal de mi (67–77: si–do–re♯–mi, con la segunda aumentada do–re♯ que
  lleva a la sensible de la dominante, y luego mi5 seis veces); y la nota ligada sola (78–81). Debajo,
  el chelo repite la cabeza del tema (mi ligado, mi ligado, la ligado, la–sol♯, 66–74) y luego barre su
  registro hacia abajo por cuartas y quintas (mi4–la3–mi3–la2–mi2, 74–78), hasta su nota más grave del
  fragmento, desde donde salta dos octavas a la anacrusa (mi4, c. 78, t. 3). La m.i. calla en 79–81 y
  vuelve en el tercer tiempo de c. 81 con las primeras corcheas del movimiento.
- **c. 101–110, el bordón que nace solo**: el chelo tiene la4 cuatro compases, *dim.*; el piano hace la
  pareja si (t. 3) → la (t. 1) una octava más abajo cada compás (si5–la5, si4–la4, si3–la3, si2–la2,
  101–105); el quinto eslabón, si1–la1 en la m.i. desde c. 105, ya es el bordón del Trio, que empieza
  en c. 110 sobre él (§13).
- **c. 141 → 142**: el bordón calla por primera vez desde c. 105; el chelo coge su figura (nota aguda en
  el t. 3 que se liga a la grave del t. 1) un grado más arriba, do♯–si, y el piano toca la frase a en
  mi, en terceras, primero en la m.i. sola (142–145) y luego doblada (146–148).
- **c. 154–161**: tras Mi7 (c. 154), el chelo baja solo por la escala de la mayor en pares oscilantes
  (si–la, sol♯–fa♯, mi–fa♯ … la–si), el piano lo dobla en décimas dos compases (159–160), y la escala
  aterriza en la2–si2: el bordón vuelve, en el chelo y en corcheas, sin anunciarse.
- **c. 181–196 → 197**: el bordón del chelo se frena (§7) y vuelve al piano (186–188). En el tercer
  tiempo se alternan la anacrusa del Scherzo (mi4 ligado: 189, 191, 193) y el si del bordón (190, 192);
  desde c. 193 la anacrusa ocupa todos los terceros tiempos (193–196) y la sexta abre el tema, *pp*.

## 6. Tensión y cima

- **La reexposición es el clímax** (c. 81–100, al 74 % del Scherzo; en el fragmento, 27 % y otra vez
  91 %). Ejes: dinámica (*f* de 20 compases, el más largo), registro (mi5, la nota más aguda del chelo
  en todo el fragmento, solo en c. 86–87 y 89), densidad (chelo y m.d. a la octava, la m.i. en
  corcheas) y ritmo (primera vez que el bajo no para). La armonía no se complica: lo nuevo es la masa.
  **Por qué funciona**: es el mismo tema que se ha desmontado durante 25 compases; el oyente lo oye
  montarse de golpe, algo que un material nuevo no podría dar.
- **Preparación por capas**: armonía (la pedal, 67–77, unos 7 s), registro (el chelo cae a mi2, 74–78),
  textura (el bajo calla, 79–81) y ritmo (la anacrusa repetida *cresc.*, 78–81). Cada eje entra por
  separado.
- **Pico de registro, antes**: la escalada (44–50) abre el ámbito más amplio del fragmento, fa♯1 (47)
  contra sol6 (49), y el bloque *f* (51–55) la remata. **Por qué separar los picos**: el registro
  extremo llega en material de paso; el tema se queda con la dinámica y la masa, y la segunda subida
  no repite la primera.
- **El Trio coloca su pico en el mismo sitio relativo**: *f* en 150–152 (46 %), sobre la dominante, y
  *f* con *sf* en 173–180 (72 %), en el regreso con los papeles cambiados.
- **Contención**: el *f* llega en golpes de uno o dos compases (16, 20, 24) hasta que el tema lo sostiene.

## 7. Final

- **El cierre del Scherzo (93–109, 16 %)**: el chelo balancea sol♯4 (t. 3) → la4 (t. 1) y el piano, en
  octavas, si → do o si → la: la tónica rodeada por sus dos notas vecinas, sobre i–iiø7–i6/4–V (93–96)
  e i–V (97–100). Luego queda solo el vecino de arriba, si, que cae por octavas hasta el bordón
  (101–105). Cadencia *p* en c. 105 y cuatro compases de bordón solo. **Por qué**: el Scherzo no acaba
  en silencio, acaba en el acompañamiento de lo que viene, y su último gesto (nota vecina que
  resuelve) es el del c. 3.
- **El cierre del Trio (177–196)** es un frenado escrito, sin *rit.*: el bordón pasa de corcheas
  (161–180) a negra y silencio (181–184), a nota tenida (185–188) y a una pareja si–la cada dos
  compases (189–193); la dinámica baja con él (*p*, *più p*, *pp*). El pulso no cambia; se alargan los
  valores. **Por qué**: así el Scherzo vuelve a tempo, sin tener que recuperarlo.
- **El final del fragmento (302–305)** es el bordón solo, como 106–109; en la obra lleva al segundo
  Trio. No hay cierre que analizar.

## 8. El piano

- **Solista y acompañante**: presenta el tema solo (1–8) y luego da los acordes del tiempo 1 (9–14).
  Con el piano solo, la síncopa es un desplazamiento; con el chelo encima, un choque entre dos
  instrumentos.
- **Golpes *f*** (16–29): la ligadura del tema, convertida en salto de séptima. Socio, no fondo.
- **Octavas que bordan** (30–50): unos 20 compases de negras *staccato*, nota–vecina–nota. Es la
  bordadura del c. 3 sin la ligadura; el chelo tiene las notas largas, que son las ligaduras estiradas.
  En B cada instrumento se queda con uno de los dos gestos del tema.
- **Imitación** (57–66): piano y chelo se pasan el fragmento; en c. 61, juntos en terceras.
- **La bordadura sobre la pedal** (67–77) y, en la reexposición, **doblar al chelo** a la octava con la
  m.i. en corcheas (81–100).
- **En el Trio**: el bordón (105–141 y 185–193; en negras, salvo en b, 117–124, donde va en corcheas),
  las sextas de b (118–124), la frase a en mi (142–152) y la melodía entera de 162 a 180.
- **Reparto**: en el Scherzo el piano lleva o comparte la línea principal en unos 55 de los 109
  compases. **Por qué así**: el chelo nunca acompaña con figuración; cuando no canta, tiene notas largas
  (B) o el bordón (Trio). Los dos papeles no se confunden.

## 9. Tres trucos de oficio

1. **Liquidar el tema antes de reexponerlo.** Cabeza (4 c.), fragmento (2 c.), bordadura (1 c.), nota
   ligada sola (56–81); luego el tema entero, *f* y más agudo. Técnica: la retransición quita capas al
   tema hasta su unidad mínima, y esa unidad, repetida, es la puerta.
2. **Cada sección empieza debajo de la anterior.** El bordón del Trio es el último eslabón de la pareja
   si–la que cae por octavas (101–105) y suena cinco compases antes del Trio; la anacrusa del Scherzo se
   alterna con el bordón al final del Trio hasta quedarse sola (189–196). Técnica: liquidar la sección
   hasta una figura mínima que ya es material de la siguiente.
3. **Contrapunto invertible para el segundo verso.** La frase a del Trio (110–113) son dos voces en
   sextas; al repetirla (114–117), las voces se intercambian y se reparten entre chelo y piano en
   décimas. b hace lo mismo (118–120 → 122–124). Técnica: en una frase sencilla a dos voces, la
   repetición invierte las voces en lugar de transportarlas; suena igual y distinta.

Un cuarto: **la escalada por quintas con la séptima en el bajo** (44–51): bajo que baja, piano que
sube y chelo que liga las fundamentales; modula y crece a la vez, sin transición aparte.

## 10. Por qué es redonda

Todo sale de dos gestos del tema: la nota ligada que desplaza el acento y la nota vecina del c. 3. El
golpe *f* es la ligadura; B, la falsa vuelta, la retransición y el cierre son la nota vecina; el Trio
está hecho de notas vecinas (la melodía do♯–si–re–do♯, el bordón la–si) y conserva el acento del tercer
tiempo en el bordón. El clímax es el tema mismo, desmontado y vuelto a montar, en el sitio de la
reexposición. Las dos costuras grandes se hacen con material de la sección que llega, así que Scherzo y
Trio se encadenan sin pausa.

## 11. Preguntas de discriminación

1. **Sin los c. 78–80: tras la pedal y el barrido del chelo, el tema *f* entra en c. 81.** Se pierde el
   último escalón de la liquidación (la nota ligada sola) y la espera rítmica: el *f* llega como un
   corte, no como una nota que crece hasta ser tema. La puerta del final del Trio (189–196) ya no
   rimaría con nada. *Eje: costura y llegadas. Probable.*
2. **La reexposición de 8 compases: tras la cima (c. 87) baja en *staccato* como c. 6–8.** Es lo que
   haría un compositor correcto: el tema *f* con más masa. Se pierden la segunda subida a mi5 (89) y la
   tensión que dura hasta c. 93; el clímax se relajaría a los seis compases y el cierre empezaría tras
   una cadencia ya oída. *Eje: forma y clímax. Probable.*
3. **c. 54 y 56 sin silencio: el 6/4 sigue sonando en 54 y el V7 se sostiene en 56.** Misma armonía,
   cadencia «más limpia». Se pierde la broma del acento ausente, que es el carácter del Scherzo, y la
   entrada *p* del tema en do deja de sorprender: la resolución más fuerte quedaría en el bloque *f* y
   la falsa vuelta sonaría a segundo tema. *Eje: llegadas y carácter. Probable.*

## 12. Lo bueno frente a lo correcto

| Compás | Qué hace Beethoven | Lo correcto pero mediocre | Por qué es mejor |
|---|---|---|---|
| 16–30 | Golpe y respuesta dos veces; el tercer golpe no espera y modula subiendo, a mi menor | Tres golpes con respuesta, luego una transición aparte a do (III) | La regla se aprende dos veces y se rompe la tercera; do se guarda para la escalada y la falsa vuelta |
| 31–43 | B: el chelo, notas largas imitadas por el bajo; el piano mantiene el motor de negras con la bordadura | Una melodía cantable nueva del chelo sobre arpegios del piano | El contraste es de ritmo, no de material; el pulso del Scherzo no se para |
| 44–50 | Cadena de séptimas en el bajo que baja mientras el piano sube a sol6 | Pedal de sol con escala ascendente y *cresc.* | Modula mientras crece; la cuña abre el registro y la llegada a do es el remate |
| 53–56 | 6/4 – silencio – V7 – silencio – tema *p* | V7 sostenido dos compases y cadencia *f* | El silencio es la broma del tema llevada a la forma; la vuelta *p* sorprende |
| 56–81 | Liquidación en cuatro escalones sobre la pedal | Pedal de dominante con escalas, o el tema entero en la dominante | El tema se desmonta y se vuelve a montar; la reexposición se oye como montaje |
| 81–93 | Tema *f* que no baja: 3 bordaduras, 2 subidas a mi5, 12 compases | Tema literal *f* con acordes llenos, 8 compases | La tensión dura hasta la cadencia, que ya es el cierre |
| 101–110 | La pareja si–la cae por octavas hasta ser el bordón | Cadencia, un compás de silencio y el Trio con su acompañamiento | El Trio nace de la última nota del Scherzo; la costura no existe |
| 114–117, 122–124 | Las sextas se invierten en décimas, repartidas entre los dos instrumentos | Repetir las sextas una octava más arriba, o pasarlas al piano | Mismo material, otra disposición; los dos tocan la frase sin doblarse |

## 13. Lo que solo se ve leyendo despacio

- **El bordón es el final de una cadena.** Si5–la5 (101–102), si4–la4, si3–la3, si2–la2 (104–105) y
  si1–la1 (m.i., desde c. 105): la misma pareja, el vecino de arriba en el tercer tiempo que resuelve
  en el primero, una octava más abajo cada compás. El quinto eslabón ya no cae: es el bordón.
- **El Trio es contrapunto invertible.** c. 110: mi3 bajo do♯4 (sexta); c. 114: el chelo mi4 sobre
  do♯3–mi3 del piano: la voz de abajo pasa arriba y las sextas se vuelven décimas. En b, el piano tiene
  do♯5 sobre mi4 (118); en c. 122, el piano mi5 en octavas y el chelo do♯4. Comprobado en los tres
  compases de cada pareja (110–112 / 114–116, 118–120 / 122–124).
- **Do es el color de la cima.** La cima del tema cae sobre Do (c. 6) y, en la reexposición, las dos
  llegadas a mi5 también (c. 87 y 89, bajo do3–mi3). Do es además la tonalidad que el diálogo enseña y
  retira (19), la del bloque *f* (51) y la de la falsa vuelta (57). La nota más alta del tema y la
  región del desarrollo son la misma cosa.
- **Los dos gestos del tema, superpuestos.** En la retransición (66–74), el chelo repite la cabeza (mi
  ligado → la) mientras el piano hace la bordadura: lo que el tema dice uno tras otro, aquí suena a la
  vez.
- **El canon de B.** El chelo canta si4–re♯4–mi4 (31–33) y el bajo lo repite dos compases después, dos
  octavas abajo (si2–re♯2–mi2, 33–35). Luego el orden se invierte: el bajo da mi3–sol♯2–la2 (39–41), el
  chelo lo repite (mi4–sol♯3–la3, 41–43) y el bajo una tercera vez (43–45). Las notas largas que
  parecen relleno son una imitación.
- **El medio del Trio es el bordón un grado más arriba.** El chelo toma la figura del bordón en do♯–si
  (142–153) y el bajo calla 19 compases (142–160). Por eso el medio suena a otra región sin melodía
  nueva.
- **Dos puertas con la misma nota, en sentidos contrarios.** 78–81: mi4 ligado cada compás, chelo y
  piano a la octava, *cresc.* hacia *f*. 189–196: mi4 en el piano solo, primero cada dos compases,
  turnándose el tercer tiempo con el si del bordón, y luego cada compás, hacia *pp*. Las dos vueltas al
  tema se preparan igual; una llega al clímax y la otra al *p* del da capo. Y el turno funciona porque
  las dos secciones tienen el acento en el mismo sitio.
- **El bajo sale antes del regreso.** La m.i. calla en 79–81 y vuelve en el tercer tiempo de c. 81 con
  las primeras corcheas del movimiento: la entrada del bajo es parte del regreso. Es el mismo recurso
  del op. 79 (c. 41–51, ver su ficha).
- **Todo es nota vecina.** La bordadura del tema (c. 3, si con do arriba y la abajo), las octavas de B,
  la melodía del Trio (do♯ con si abajo y re arriba: la misma bordadura doble, un tono más alta, con el
  orden cambiado y en blancas con puntillo), el bordón (la–si), el medio (do♯–si) y el cierre (sol♯–la,
  si–la). La unidad del movimiento no está en un tema, sino en una segunda que resuelve.
