# Dvořák: Sinfonía n.º 9 op. 95 «Del Nuevo Mundo», II. Largo

> Fuente: `repertorio/corpus/dvorak-sinf9-largo.ly` (incluye `fuentes-convertidas/dvorak-sinf9/Sym9-lys/`) · corpus: `dvorak-sinf9-largo` · leída el 14-12-2026 (segunda pasada)

## 1. Identidad

- **Autor y obra**: Antonín Dvořák, Sinfonía n.º 9 en mi menor op. 95 (1893), segundo movimiento,
  completo.
- **Plantilla**: orquesta. Dos flautas, oboe, corno inglés, dos clarinetes, dos fagotes, cuatro
  trompas, dos trompetas, tres trombones y tuba, y la cuerda (con sordina desde el c. 5, según la
  fuente). El corpus quita los timbales.
- **Carácter**: canción lenta, pastoral y nostálgica, enmarcada por un coral de metales; el medio
  es un lamento en menor que acaba en una cima *ff*.
- **Tempo y compás**: Largo, 4/4 (un compás de 2/4, el c. 34). El corpus toma ♩ = 42; la fuente de
  Mutopia escribe ♩ = 52 y acelera en el medio (*Un poco più mosso* c. 46, *Poco meno mosso* c. 54,
  *Poco più mosso* c. 64, *Meno* c. 78, *Tempo I* c. 101, *Molto Adagio* c. 126). El texto no
  muestra los calderones ni los solistas; salen del `.ly` fuente.
- **Duración**: 127 compases, unos 12 min a ♩ = 42 (unos 11 con los *mosso* del medio).
- **Tonalidad**: re bemol mayor. El medio, en do sostenido menor (la tónica menor, escrita con
  sostenidos); pasa a do sostenido mayor (c. 89) y la cima cae en la mayor (c. 96).

## 2. Mapa

| Sección | Compases | Función | Tonalidad | Qué es |
|---|---|---|---|---|
| Coral I | 1–4 | inicio, marco | mi → re♭ | Vientos graves y metales, *ppp* < *f* |
| Puente | 5–6 | inicio | Re♭ | La cuerda con sordina toma el acorde, *ppp*; el contrabajo baja a re♭1 |
| A | 7–18 | inicio, apretado (1) | Re♭ | El tema en el corno inglés: a (7–10), b (11–14), a′ (15–18) |
| Eco | 19–20 | respiración | Re♭ | Clarinetes y fagotes repiten la cadencia, sin cuerda |
| Coral II | 21–26 | transición, primer pico | Re♭ | Arpegio de relevo (chelo → flauta); el coral en las maderas agudas, *ff* en c. 25 |
| A2 | 26–35 | medio, suelto (2) | Re♭ (pedal) | El tema en los violines, sin cadencia, liquidado (c. 32–34) hasta una sexta aumentada (c. 35) |
| A3 | 36–41 | regreso comprimido | Re♭ | Solo a′; cadencia plagal (c. 39) y eco |
| Liquidación | 42–45 | final de sección | Re♭ | La cabeza del tema en las trompas, cada vez más corta |
| B1 | 46–53 | medio, suelto (3) | do♯ m | Lamento en flauta y oboe, sin bajo; 2 + 2 + 2 + 2 |
| B2 | 54–63 | medio, suelto (3) | do♯ m | Notas largas en oboe y corno inglés sobre un bajo *pizz.* que camina; 5 + 5 |
| B1′ | 64–77 | medio → segundo pico | do♯ m (napolitana) | El lamento en los violines, con contracanto; *ff* en c. 71; seis compases sobre la dominante |
| B2′ | 78–86 | medio | do♯ m | B2 por dentro (clarinetes, chelo) con una melodía nueva encima |
| Recuerdo | 87–89 | transición | do♯ m → Do♯ | Cabeza del lamento en grave; el último acorde ya es mayor |
| B3 | 90–95 | preparación (4) | Do♯ | Gorjeos en sextillos que pasan de un oboe al tutti; sol♯ en todas las maderas |
| Cima | 96–100 | clímax | La (♭VI) | Tutti *ff*; se deshace bajando por octavas |
| A′ | 101–113 | regreso, menguado | Re♭ | El tema en el corno inglés; b roto por calderones; dúo; cadencia plagal menor |
| Coda | 113–127 | final | Re♭ | Ecos, la línea de los violines que baja, el coral, el acorde de los contrabajos |

Es un ternario A–B–A′ con un marco: el coral abre, separa (c. 22) y cierra (c. 120). Por compases,
A ocupa 1–45 (35 %), B 46–100 (43 %) y A′ con la coda 101–127 (21 %).

## 3. El tema

- **Frase: 12 compases, a–b–a′ de 4 + 4 + 4** (c. 7–18), más 2 de eco. a es 2 + 2: la cabeza
  (c. 7), un compás abierto (c. 8), la cabeza otra vez (c. 9) y el cierre (c. 10). Al repetir la
  cabeza en vez de seguir, la frase se queda en la memoria a la primera, como una canción.
- **Célula**: 3̂–5̂–5̂ / 3̂–2̂–1̂ (fa4–la♭4–la♭4, fa4–mi♭4–re♭4), con corchea con puntillo y
  semicorchea. a es pentatónica (1̂, 2̂, 3̂, 5̂), sin sensible. Por eso suena a canción popular y no a
  aria, y por eso la sensible puede guardarse para las cadencias. La bajada 3̂–2̂–1̂ es lo que el
  movimiento reutiliza (§13).
- **b se queda quieta** (c. 11–14): una unidad de 2 compases dicha dos veces literal sobre un sol♭
  (IV) tenido. Es la parte de más tensión del tema (sube a re♭5 y añade 6̂ y 7̂), pero la armonía no
  se mueve. La tensión es de registro, no de armonía, y así el único movimiento real del tema queda
  para a′.
- **a′ cambia la dirección de la segunda mitad** (c. 17): la cabeza sube (re♭5–mi♭5–fa5) en vez de
  bajar, mientras el bajo baja por grados (re♭–do–si♭–la♭). Es el único movimiento contrario del
  tema y lleva a la cima, fa5. Ahí cae la cima porque es el último momento antes de la cadencia: el
  tema empieza a cerrar subiendo.
- **El bajo casi no se mueve**: pedal de tónica en a, pedal de IV en b. Así, las cuatro negras que
  bajan en c. 17 se oyen como un acontecimiento. Un bajo activo desde el c. 7 se las habría comido.
- **El acorde que se desliza** (c. 9–10): el segundo violín sube por semitonos (la♭3–la3–si♭3–do4–re♭4)
  por debajo de la melodía; durante un tiempo suena un acorde aumentado. Es la única alteración del
  tema y deja la puerta abierta al cromatismo del medio.

## 4. Qué vuelve y cómo

| Regreso | Compases | Clase | Qué cambia y por qué |
|---|---|---|---|
| Coral II | 21–26 | transportado | El coral I una tercera menor abajo, que lo hace empezar en re♭ (§13); en las maderas agudas, *ff*. Tras el tema, el marco ya no viene de lejos |
| A2 | 26–35 | variado y abierto | El tema en los violines; c. 27 cambia la bajada por 4̂–2̂–3̂ y no cierra; diez compases sobre pedal de tónica sin cadencia. Tras el *ff* del coral, un segundo tema completo sería redundante: mejor un tema que no llega |
| A3 | 36–41 | comprimido | Solo a′: b ya se oyó. La cadencia es plagal (c. 39), más blanda que la de c. 18, porque viene a cerrar la sección, no a abrir una frase nueva |
| B1′ | 64–71 | variado, capas nuevas | El lamento sube a los violines; se añaden contracanto y semicorcheas; el último par de compases se armoniza con la napolitana en lugar de con VI (c. 70 frente a c. 52) |
| B2′ | 78–86 | por dentro | La melodía de B2 baja al clarinete 2, una octava abajo (c. 78–82 ≈ c. 54–58), y el bajo de B2 pasa al chelo; encima, una melodía nueva en los violines. Se reconoce por la armonía y suena nueva por arriba |
| A′ a | 101–104 | literal | El corno inglés, nota por nota; la cuerda reducida a solistas. Lo conocido vuelve igual para que se note lo que cambia después |
| A′ b | 105–109 | roto | Las mismas notas que c. 11–14, desplazadas por tres silencios con calderón (§13) |
| A′ a′ | 110–113 | reducido y luego tutti | Dúo de violín y chelo solos (c. 110–111); el tutti solo vuelve para la subida (c. 112) y la cadencia |
| Coral III | 120–123 | = coral II | Las mismas notas que el coral II, con la instrumentación y la dinámica del coral I (vientos graves, *pp* < *f* >) |

Cada regreso del tema pierde algo: A2 la cadencia, A3 la frase b, A′ la continuidad de b y casi
toda la cuerda. Lo que no pierde nada es el marco: el coral vuelve entero las tres veces.

## 5. Costuras

- **c. 4 → 5 → 7**: el coral cierra *f* en re♭ y la cuerda retoma el mismo acorde *ppp*. Así el
  cambio de timbre se oye sin cambiar de armonía. Dos compases de acorde solo (con el contrabajo que
  baja a re♭1, el suelo) antes de que entre el corno inglés: el oyente ya está en casa cuando llega
  la melodía.
- **c. 18 → 19–20**: el eco quita la cuerda, que había sostenido todo el tema. Una cadencia repetida
  por otro timbre funciona como respiración y alarga la llegada sin una frase nueva.
- **c. 21**: el chelo arpegia de re♭2 a re♭4 y la flauta lo continúa hasta la♭5, sobre un re♭ tenido
  de trompa. Es un acorde, no un motivo, y lo que hace es llevar el registro del grave al agudo, que
  es donde va a sonar el coral II.
- **c. 25 → 26**: el *ff* se corta y la cuerda entra *ppp* en el mismo acorde. La caída de dinámica
  sobre la misma armonía separa marco y tema sin silencio.
- **c. 32–34 → 35 → 36**: la unidad se reduce de 2 compases a 1 y a ½. El c. 34 es de 2/4 para
  que la media unidad no tenga que rellenarse. Luego, en vez de una dominante, una sexta aumentada
  sobre el pedal (si♭♭–re♭–fa♭–sol, c. 35) que resuelve en re♭. El tema vuelve (c. 36) sin cadencia
  perfecta previa, deslizándose.
- **c. 45 → 46**: la trompa sostiene la♭4 = sol♯4, quinta de las dos tonalidades, y la flauta entra
  con mi5. Basta una nota (fa → mi, la tercera) para pasar de mayor a menor. La nota común se oye y
  la nota que cambia es la que define el modo.
- **c. 63 → 64**: el trémolo del primer violín, que acompañaba, termina con do♯5–re♯5 y sigue con
  el lamento. El que acompaña empieza a cantar sin un compás de transición.
- **c. 72–77 → 78**: la cima de c. 71 no cadencia. Se deshace en seis compases sobre la dominante:
  el primer violín baja, casi siempre por semitonos, de re6 a mi4, de *fp* a *pp*, y la dominante grave llega al
  final (chelo c. 76, contrabajo c. 77, *ppp*). La tónica llega en c. 78, *pp*, como principio de
  B2′. La cadencia de la cima se la traga la sección siguiente.
- **c. 88 → 89 → 90**: un acorde de la con séptima (la–do♯–mi–sol) resuelve en do♯ *mayor* (mi♯ en
  la viola, c. 89). La sección de los pájaros ya empieza en mayor y no necesita cambiar el modo
  delante del oyente.
- **c. 100 → 101**: el regreso no tiene dominante. La mayor pasa a re♭ por movimiento mínimo: do♯ =
  re♭ se queda (viola y chelo), mi → fa sube un semitono, la → la♭ baja otro (primer violín, c. 100–101);
  el contrabajo sube de la0 a re♭1. El tema vuelve sin preparación audible, como un recuerdo, no como
  una llegada.

## 6. Tensión y cima

- **Una escalera de picos, cada uno con un eje más**: c. 18 (*f*, el tema), c. 25 (*ff*, 20 %, un
  acorde de maderas y metales, sin melodía), c. 53 (*f*, la cima de B1 en do♯6), c. 71 (*ff*, 56 %)
  y c. 96 (*ff* tutti, 76 % de los compases, un 73 % del tiempo).
- **c. 71 es un pico sin suelo**: chelos y contrabajos callan de c. 64 a c. 75. El *ff*, con la
  flauta en sol♯6 y el primer violín bajando por semitonos desde re6, tiene como nota más grave el
  sol♯4 de la viola. Suena a grito, no a llegada, y deja el peso de la orquesta para c. 96.
- **La preparación de c. 96** (c. 90–95, unos 30 s): un oboe solo con un giro en sextillos; lo toman
  los clarinetes, las flautas, los violines y, en c. 94, todos, con sol♯ repetido en todas las
  maderas, del fagot a la flauta. Ejes: densidad, dinámica (*p* → *f*) y ritmo (los valores más
  rápidos de la obra), sobre una armonía que no se mueve. Es acumulación, no modulación.
- **La cima es una cadencia rota a ♭VI**: tras la dominante de do♯, la mayor, con la tercera en el
  bajo hasta c. 99. Ese la es el acorde de color del marco (si♭♭, c. 3), así que la cima suena a
  algo ya oído en otro lugar. Las trompetas cantan la cabeza del Largo en la mayor
  (3̂–5̂–5̂ / 3̂–2̂–1̂, c. 96–97). Los trombones tocan un arpegio con puntillo que no aparece antes en el
  movimiento (es el tema del primer movimiento, que el corpus no tiene).
- **Se deshace bajando** (c. 97–100): la figura de los violines baja por octavas (la6 → la3) y las
  trompetas repiten la cola 3̂–2̂–1̂, cada vez más suave, hasta que se queda en negras iguales. Cuatro
  compases, sin retransición: la cima es la bisagra del regreso.
- **Contención**: el tema principal no pasa de *f* y solo en su cadencia (c. 18, 39, 112). Los
  *ff* son del marco y del medio; la canción nunca grita.

## 7. Final

- **Tres cadencias del tema, cada una con menos dominante**: c. 18, V–I (bajo la♭–re♭); c. 39, IV–I
  (sol♭–re♭); c. 113, iv menor–I (sol♭ con si♭♭, la cadencia del coral, c. 3–4). La última es la
  más blanda armónicamente y la más final, porque es la del marco: tema y marco cierran igual.
- **Codetta (c. 113–120)**: el arpegio de relevo (oboe y violín, c. 113–114), el eco de los
  clarinetes dos veces (c. 114–115) sobre un re♭ de trompa, y una línea de los primeros violines, sin
  nadie más desde c. 117, que baja de re♭6 a re♭4. Acaba fa–mi♭–re♭–si♭3–re♭4: 3̂–2̂–1̂ y una
  cadencia pentatónica (6̂–1̂), sin sensible, como la a del tema.
- **El coral, desde casa (c. 120–123)**: las notas del coral II con el color del coral I. Al
  principio iba de lejos a casa; ahora sale de casa y vuelve.
- **Arpegio y acorde de contrabajos (c. 123–127)**: el chelo arpegia (como c. 21), los violines
  suben a la♭6 y la cuerda sostiene re♭ con el primer violín en re♭7, la nota más alta de la obra,
  *ppp*. En c. 126 se corta todo y quedan los contrabajos solos, divididos (re♭1–la♭1–re♭2–fa2). Lo
  único nuevo del final es el registro: el agudo extremo y el grave extremo, separados por un compás.

## 8. La orquesta

- **Bajo el tema (c. 7–18)**: la cuerda con sordina es un colchón de acordes. El primer violín va
  por debajo del corno inglés (re♭4–do4), nunca encima: nada compite con el registro del solo. En b,
  los clarinetes doblan la melodía una décima abajo (c. 11–14). Es un refuerzo de color en la parte
  más tensa, no una voz nueva.
- **La cuerda canta en décimas** (c. 26–35): primer violín con el tema; viola y chelo, una décima
  abajo (c. 27–34); el segundo violín, un fa4 tenido y luego sincopado (c. 30–31); el contrabajo, un
  pedal de re♭2 de diez compases. Melodía doblada más pedal: suena más lleno que en el corno inglés
  sin que la armonía se mueva.
- **Las trompas cierran con la cabeza** (c. 42–45): el acompañamiento se reduce al pedal y la cabeza
  pasa a las trompas, que hasta entonces solo habían tocado el coral. Marco y tema se tocan en el
  mismo timbre.
- **El lamento flota** (c. 46–51 y 64–75): sin chelos ni contrabajos. Tras una sección con el suelo
  en re♭1, el registro medio solo ya es contraste.
- **El bajo que camina** (c. 54–63): el contrabajo, *pizz.*, en corcheas seguidas diez compases; la
  melodía son notas largas (sol♯–la–sol♯). Los papeles se invierten: la línea que se mueve es el bajo.
  El primer violín, en trémolo de dedo, da destellos de un tiempo. Tres capas con tres ritmos
  distintos (blancas, corcheas, fusas) que no se estorban.
- **Contracanto en dirección contraria** (c. 64–71): el lamento baja (3̂–2̂–1̂) y flauta y oboe suben
  en tresillo hasta una nota tenida (do♯5–re♯5–mi5 → fa♯5). Los clarinetes, en semicorcheas de acorde
  quebrado, son el motor.
- **La figura cambia de instrumento** (c. 78–86): el bajo que caminaba pasa al chelo, con trémolo;
  el segundo violín toca acordes *pizz.* a contratiempo y la melodía vieja va en el clarinete 2. El
  acompañamiento es casi el mismo; lo nuevo es lo que va encima.
- **El acompañamiento es el material** (c. 90–95): gorjeos que se pasan entre maderas y violines.
- **A′ con solistas** (c. 101–111): 4 violines, luego 2, 2 violas, 2 chelos, 2 contrabajos (fuente).
  En c. 110–111, violín y chelo solos: el chelo va una tercera abajo y luego baja por semitonos. Es la
  textura más fina de la obra, justo antes del último tutti (c. 112).
- **Socio**: el acompañamiento canta (dobla, contracanta o lleva el tema) en más de 40 compases:
  c. 11–14, 27–35, 42–45, 54–63, 64–71, 78–86, 96–100, 105–111.

## 9. Tres trucos de oficio

1. **Un marco armónico que, transportado, empieza en casa.** El coral I va de mi a re♭ en cuatro
   compases (c. 1–4). Los corales II y III son el mismo coral una tercera menor abajo (la distancia
   de mi = fa♭ a re♭), con el último acorde doblado a re♭ (c. 22–25, 120–123). Técnica: un marco de
   acordes sin melodía, que la primera vez llega de lejos y luego, transportado justo esa distancia,
   empieza en la tónica.
2. **Liquidar la cabeza hasta una nota común.** c. 42–45: la cabeza entera dos veces, luego mitades,
   luego un arpegio y la♭4 tenido, que es sol♯, la quinta de do♯ menor (c. 46). Lo mismo, más corto,
   en c. 32–34, con un compás de 2/4 para la media unidad. Técnica: acortar el motivo hasta que solo
   quede la nota que comparten la sección que acaba y la que empieza.
3. **El regreso que mengua: mismas notas, otro tiempo, menos gente.** En A′, a vuelve literal
   (c. 101–104). b repite las notas de c. 13–14, pero tres calderones las desplazan; luego viene un
   dúo (c. 110–111) y el tutti solo para la cadencia (c. 112). Técnica: repetir literal lo que el
   oyente reconoce y quebrar por dentro, con silencios y con menos instrumentos, la frase que tenía
   más tensión.

Un cuarto: **la cima por cadencia rota al acorde de color del marco** (c. 95–96) y el regreso desde
ahí por movimiento mínimo de voces (c. 100–101), sin dominante.

## 10. Por qué es redonda

Tiene pocas ideas: el coral, el tema, el lamento, la línea de notas largas y los gorjeos. Las une
una bajada (3̂–2̂–1̂: tema, lamento, cima, última frase) y un acorde (la / si♭♭, que colorea el coral,
prepara dos regresos y es la tonalidad del clímax). Los picos suben por ejes que se van sumando, y
el más alto se guarda el bajo y el tutti. Cada regreso del tema pierde algo y el marco no pierde
nada, de modo que el final es a la vez el tema más frágil y el coral más firme.

## 11. Preguntas de discriminación

1. **A′ b completa (c. 105–109)**: las notas de c. 11–14, seguidas, sin calderones y con la cuerda
   entera. *Qué se pierde*: el regreso se vuelve copia de la exposición después de una cima. Los
   silencios convierten la frase más tensa en un recuerdo que se interrumpe y preparan el dúo y el
   último tutti. *Eje*: repetición y forma (regreso que mengua). *Juicio*: seguro.
2. **La cadencia de c. 113 con dominante**: la♭ en el bajo (V–I), como en c. 18. *Qué se pierde*: la
   escalera de cadencias (V–I, IV–I, iv–I) y la rima con el coral. El final del tema sonaría a
   primera exposición, no a última vuelta, y el coral III tendría que volver a convencer de una
   tónica ya afirmada. *Eje*: llegadas y color. *Juicio*: probable; la versión V–I es correcta y más
   rotunda, pero no rima.
3. **La cima en do♯ mayor (c. 96)**: la dominante de c. 94–95 resuelve en su tónica. *Qué se pierde*:
   el color del marco en el clímax y el regreso por semitonos. Do♯ = re♭, así que en c. 101 el tema
   volvería en la misma tonalidad, sin ningún paso, como una continuación. *Eje*: llegadas, costura
   y color. *Juicio*: probable; una cima en la tónica es defendible, pero aplana la vuelta.

## 12. Lo bueno frente a lo correcto

| Compás | Qué hace Dvořák | Qué haría un compositor correcto | Por qué es mejor |
|---|---|---|---|
| 1–4 | Empieza en mi mayor y llega a re♭ en cuatro acordes | Introducción en re♭: I–IV–V–I en los metales | Re♭ es una llegada, no un dato. El acorde de paso (si♭♭) se convierte en el color de toda la obra |
| 11–14 | b repite literal una unidad de 2 compases sobre IV tenido | Una secuencia ascendente (IV–V–vi) para crear tensión | La canción sigue siendo canción; el único movimiento armónico se guarda para c. 17, y por eso la cima fa5 se oye |
| 26–35 | El tema en los violines, sin cadencia, sobre pedal de tónica, liquidado hasta una sexta aumentada | El tema completo otra vez, en cuerdas, con su cadencia | Tras el *ff* del coral, la segunda exposición sería redundante; un tema que no llega sostiene la sección y vuelve a llevar al acorde de color |
| 18 / 39 / 113 | V–I, IV–I y iv–I | Tres cadencias perfectas iguales | Jerarquía de llegadas al revés: cada cierre es más blando y la última rima con el marco |
| 46–51, 64–75 | El lamento sin bajo, también en su pico *ff* (c. 71) | Pedal de do♯ en chelos y contrabajos bajo el lamento | El contraste de registro con A, y el peso de la orquesta reservado para c. 96 |
| 78–86 | La melodía de B2 en el clarinete 2 y una melodía nueva encima | B2 repetida igual, o una sección nueva | La sección suena nueva y se oye como la misma, porque el bajo y la armonía son de B2 |
| 95–96 | Cadencia rota a la mayor (♭VI) | Cima en do♯ mayor, la tónica de la sección | El clímax trae el color del marco y permite volver a re♭ por semitonos |
| 105–109 | b rota por tres calderones y tocada por dos violines | b completa en tutti, como en la exposición | El regreso es un recuerdo que se apaga y deja el último tutti (c. 112) como la última llegada |

## 13. Lo que solo se ve leyendo despacio

- **El acorde la / si♭♭ resuelve en re♭ por semitonos cinco veces.** En c. 3 (si♭♭ → sol♭ menor →
  re♭), c. 35 (sexta aumentada sobre si♭♭ → re♭), c. 88–89 (la7 → do♯ mayor), c. 100–101 (la → re♭:
  do♯ se queda, mi → fa, la → la♭) y c. 111 (si♭♭3 del chelo con mi♮4 del violín → c. 112). La única
  vez que ese acorde no va a casa es c. 68–70: la7 resuelve en re mayor, la napolitana, y lleva al
  grito de c. 71. El mismo acorde, a casa en el marco y fuera en el lamento.
- **La napolitana se anuncia en el bajo**: el contrabajo *pizz.* ya arpegia re mayor en c. 55 y c. 61
  (fa♯–la–re). Lo que en B1′ es el acorde de la cima había pasado por debajo, en *pp*, dos veces.
- **Los corales II y III son el coral I una tercera menor abajo** (c. 22 ≈ c. 1, mi → si♭/re pasa a
  re♭ → sol/si; c. 23 ≈ c. 2; c. 24 ≈ c. 3), y solo el último acorde se dobla a re♭. El intervalo de
  transporte es justo el que separa el mi inicial de la tónica.
- **B2 y B2′ tienen el mismo bajo**: c. 80 = c. 56 y c. 84 = c. 60 nota por nota (chelo una octava
  arriba del contrabajo), y la cadencia de c. 62 repite el bajo de c. 57. B2 son dos frases de 5
  compases con la misma cadencia (c. 57 = c. 62 en el bajo).
- **Los calderones solo desplazan** (c. 107–109): en c. 107 la unidad se para una nota antes del
  si♭4, que llega sola en c. 108. La última unidad empieza en el cuarto tiempo de c. 108 en vez del
  primero. Ni una nota nueva: el tiempo es lo que cambia.
- **b, en A′, sobre la tónica**: en la exposición, b tenía sol♭ en el bajo (IV en estado
  fundamental, c. 11, sin contrabajo); en A′, el contrabajo pone re♭2 debajo del sol♭ del chelo
  (c. 105–109). El regreso ni siquiera sale de casa para la subdominante.
- **La voz cromática sube arriba**: el la♭–la–si♭–do–re♭ del segundo violín (c. 9–10) vuelve en c. 103–104
  en los primeros violines, encima. Con la cuerda reducida a solistas, la voz que antes estaba
  escondida se oye.
- **La cola de la cima se para en 2̂** (c. 100): las trompetas terminan do♯–si–la–si en negras
  iguales; el si (2̂ de la) queda suspendido y el corno inglés entra con 3̂ de re♭ (c. 101).
