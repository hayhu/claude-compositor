# Beethoven: Sonata op. 10 n.º 2, III. Presto

> Fuente: `repertorio/corpus/beethoven-op10-2-presto.ly` (Mutopia, ed. Breitkopf & Härtel) · corpus: `beethoven-op10-2-presto` · leída el 14-12-2026 (segunda pasada, revisada)

## 1. Identidad

- **Autor y obra**: Ludwig van Beethoven, Sonata para piano n.º 6 op. 10 n.º 2 (1796–1798), III. Presto. Obra completa.
- **Plantilla**: piano solo.
- **Carácter**: rápido, humorístico y contrapuntístico. *Moto perpetuo* de corcheas y semicorcheas
  picadas, con un tema que suena a sujeto de fuga.
- **Tempo y compás**: Presto, 2/4, fa mayor; negra = 148 es el tempo que pone la fuente, no Beethoven.
- **Duración**: 300 compases en el corpus, que **despliega las dos repeticiones** (1–32 = 33–64;
  65–181 = 183–299). La partitura escrita tiene unos 150. Con repeticiones, unos 4 min; sin ellas, 2 min.
- **Forma**: sonata en dos partes repetidas: exposición (1–32), desarrollo (65–118), reexposición
  (119–181). La reexposición no repite la ruta de la exposición: vuelve a desarrollar.
- **Numeración**: la del corpus (desplegada), la primera vez de cada parte. c. 1 incluye la anacrusa
  (do3 de la izquierda). El texto omite las apoyaturas del desarrollo (c. 65–67); están en el `.ly`.

## 2. Mapa

| Sección | Compases | Función | Tonalidad | Qué es |
|---|---|---|---|---|
| 1.ª y 2.ª entrada | 1–8 | inicio, apretado | Fa → Do | El sujeto en el bajo solo; luego arriba, en la octava, con un contrasujeto que modula |
| 3.ª entrada y ampliación | 9–16 | inicio, apretado | Do | El sujeto en la quinta, sobre terceras; secuencia y salto a fa6 *sf* |
| Semicorcheas | 17–22 | medio, suelto | Do | Escalas y giros cadenciales, cadencia *f* |
| Tema conclusivo | 23–32 | final de la exposición | Do | Pedal de do2, acordes repetidos en el grave, *fp*; 4 + 4 c. y cadencia |
| (Repetición) | 33–64 | — | — | Literal; c. 64 es la segunda casilla: mi♭ en lugar de do |
| Desarrollo 1 | 65–82 | medio, suelto | La♭ → si♭ m → fa m | El esqueleto del sujeto en octavas *f*; el sujeto en la♭ y en canon a un compás |
| Desarrollo 2 | 83–100 | medio, apretado | fa m → do m → sol m → re m → V | El giro del sujeto en contrapunto doble a dos voces sobre un bajo por quintas que baja de registro; *sf* cada compás |
| Remanso | 101–108 | suelto, *p* | Re | El bajo y la armonía del tema conclusivo, en re mayor, con una línea nueva en el agudo |
| Retransición | 109–118 | suelta | círculo de quintas → V | La línea nueva en secuencia, con la izquierda en espejo; el bajo baja de re5 a do2 |
| Reexposición 1 | 119–138 | regreso, variado | Fa → sol m → Si♭ | El sujeto en el bajo con las semicorcheas encima, en contrapunto doble, tres veces |
| Clímax | 139–156 | suelto, el punto más tenso | si♭ m → V | La cabeza en octavas quebradas *p* → *ff*, sexta aumentada, dos llegadas a la dominante |
| Tema conclusivo | 157–164 | final | Fa | 23–30 transportado |
| Ampliación y cadencia | 165–181 | final | Fa | El conclusivo dos octavas arriba, *cresc.*; célula cadencial que baja por registros, *ff* |
| (Repetición) | 182–299 | — | — | c. 182 es la primera casilla (mi♭ otra vez); 183–299 = 65–181; c. 300, silencio final |

**Por qué así**: la obra no tiene segundo tema. Todo sale del sujeto, y el contraste lo dan el registro
(el conclusivo en el grave), el modo (re mayor en el remanso) y la textura (fuga, homofonía, canon). Una
sonata monotemática en *Presto* solo se sostiene si cada sección cambia la manera de tratar la misma
célula.

## 3. El tema

- **El sujeto**: cuatro compases de corcheas picadas. Tres fa y caída a do; tres la y caída a fa; dos do
  y un giro de semicorcheas (do–re–do–si♭); dos la y otro giro. Las notas de comienzo de compás (fa, la,
  do) son el acorde de tónica: un arpegio escrito como una fanfarria que tartamudea. **Por qué se
  recuerda**: la nota repetida es el ritmo, la caída de cuarta es la forma, y las dos se reconocen en
  cualquier registro y en cualquier voz. Tiene dos células: la cabeza (nota repetida y caída, c. 1) y el
  giro (dos corcheas y cuatro semicorcheas, c. 3); el desarrollo las trabaja por separado.
- **Por qué empieza en el bajo solo**: cuatro compases sin acompañamiento hacen del tema un objeto, no una
  melodía acompañada; cuando la derecha entra (c. 5), el oyente oye dos voces y no tema + relleno.
- **Por qué la segunda entrada va en la octava y no en la quinta**: no es una fuga de verdad. Entrando
  otra vez en fa, el contrasujeto de la izquierda puede modular por dentro: baja de la3 a do3 y sube por
  grados hasta si♮3 (c. 5–8), y ese si♮ lleva a do. La tercera entrada (c. 9) llega en un tono nuevo, no
  como respuesta.
- **Una escalera de registros**: las entradas suben fa3 (c. 1), fa4 (c. 5), do5 (c. 9); la secuencia llega
  a la5 (c. 13) y el salto, a fa6 (c. 15). Tres octavas en quince compases: la «fuga» es en realidad la
  manera de subir del grave al techo del teclado.
- **De fuga a homofonía, sin perder la línea**: en la tercera entrada la izquierda toca terceras, pero la
  voz de arriba de esas terceras repite el perfil del contrasujeto (c. 10–11 ≈ c. 6–7). La textura se vuelve
  homofónica y el contrapunto sigue dentro.
- **La cima (13–16)**: los dos últimos compases del sujeto, en secuencia (la mayor → re menor, 13–14). En
  lugar de seguir subiendo, c. 15 salta una octava: el fa5 de c. 14 reaparece como fa6 *sf*, y ese fa6 es
  la séptima de la dominante (sol–si–re en la izquierda). **Por qué**: la nota más alta de la obra es una
  disonancia ya oída, desplazada de registro, que resuelve en mi6 con el giro hecho cromático
  (mi6–re♯6–mi6). La secuencia se corta por sorpresa y no se gasta ninguna altura nueva.

## 4. Qué vuelve y cómo

| Regreso | Compases | Clase | Qué cambia y por qué |
|---|---|---|---|
| Exposición | 33–64 | literal | Solo la casilla (c. 64), que es la bisagra del desarrollo |
| Esqueleto del sujeto | 65–68 | reducido | Solo las notas de comienzo de compás, ahora la♭–do–mi♭–sol (una séptima), en octavas *f*, con el ritmo del giro en cada compás |
| Sujeto en la♭ | 69–82 | transportado, en canon | La izquierda imita a la derecha un compás después, una octava abajo (73–81); la imitación cambia una nota (la♮4, c. 76) para ir a si♭ menor |
| El giro | 83–98 | fragmentado | Solo el tercer compás del sujeto, con la bordadura por abajo (como el giro de la cima, c. 15) en lugar de por arriba (c. 3), en dos voces que se lo pasan |
| Tema conclusivo | 101–108 | bajo y armonía, en re mayor | El bajo del conclusivo, una novena arriba; arriba, acordes repetidos y una línea nueva. Es el sitio más quieto y más lejano de la obra |
| Sujeto en la reexposición | 119–138 | variado, una capa nueva | En el bajo, como en c. 1 pero una octava más grave, con las semicorcheas de 17–19 encima; en 123–125 se cambian las manos; luego en sol menor y si♭. El regreso se reconoce por el bajo y lo nuevo está arriba |
| Semicorcheas (17–22) | — | absorbidas | No vuelven solas: son el contrapunto del sujeto |
| Cabeza en si♭ menor | 139–151 | transformada | En octavas quebradas, con la caída acortada a una tercera |
| Tema conclusivo | 157–172 | transportado y elevado | 23–30 en fa, literal; luego dos octavas arriba sobre la misma pedal, con la cabeza en el tenor |

**Por qué la reexposición no repite las entradas de fuga**: ya se han oído dos veces (1–8 y 33–40); una
tercera sería mecánica. Superponer el sujeto y las semicorcheas comprime: lo que en la exposición sonaba
uno detrás del otro ahora suena a la vez, y la ruta tonal se va hacia la subdominante en lugar de a la
dominante.

## 5. Costuras

- **c. 4 → 5**: la derecha entra con su anacrusa (do4) mientras la izquierda acaba el sujeto, como en una
  fuga: cada voz entra sobre la cola de la anterior.
- **c. 14 → 15**: la secuencia se corta con un salto de octava (fa5 → fa6 *sf*). El registro hace de
  costura y de cima a la vez.
- **c. 22 → 23**: escala de re5 a re4 que cae en do4 *fp*; los acordes del conclusivo están en el grave
  (mi3–do4: la derecha baja al registro de la izquierda). **Por qué**: tras el brillo de las semicorcheas, el
  cierre suena apagado, y el oyente no lo toma por otro tema sino por una cola. Dentro del
  acompañamiento, la izquierda toca la cabeza del sujeto en do (do3–do3–do3–sol2) sobre la pedal.
- **c. 32 → 33 y c. 64 → 65, la bisagra**: las dos casillas ponen una corchea en el sitio de la anacrusa
  del sujeto. La primera es do, en la izquierda sola, y vuelve fa. La segunda es mi♭ en octavas *f*, y el
  esqueleto arranca en la♭ (c. 65): el mismo intervalo de anacrusa (cuarta que sube), en otro tono. El
  sitio es conocido y la nota es otra. Lo mismo en c. 182 para repetir la segunda parte.
- **c. 94 → 101**: si♭1 en el bajo y sol♯ arriba (sexta aumentada) abren la dominante de re menor (95).
  Cuatro compases de pedal de la con sol♯4–la4 en blancas *sf* arriba y el giro apilado en sextas en las
  voces de dentro; luego la derecha sola, *p*, oscila la5–sol♯5 en semicorcheas (99–100). Son las mismas
  dos notas, aceleradas, una octava arriba y sin acento: la tensión se disuelve sin cambiar de acorde. La
  dominante resuelve en re **mayor** (101). **Por qué**: tras 18 compases de *sf* en menor, el cambio de
  modo hace de remanso sin tener que modular.
- **Retransición (109–118)**: la línea nueva del remanso (103–104) baja en secuencia, un grado cada dos
  compases (desde la5, sol5, fa5), sobre una voz interior que baja por semitonos (fa♯5–fa5–mi5–mi♭5–re5, un compás
  cada nota). La izquierda la acompaña en espejo (§13) y baja sin pararse de re5 a do3 por el círculo de
  quintas (re–sol–do–fa–si♭); en 114–116 la derecha se queda tres compases en sol–si♭ sobre el bajo que
  sigue bajando: la dominante se oye arriba antes de llegar al bajo.
- **c. 117 → 119, la costura invisible**: las semicorcheas de la derecha empiezan en c. 117, *f*, dos
  compases antes que el sujeto, y siguen sin cortes en 119–122. La anacrusa del sujeto (do) se convierte
  en un tresillo *ff* del bajo, do2–re2–mi2 → fa2. **Por qué**: la reexposición no llega tras una pausa; el
  oyente reconoce el sujeto en el bajo cuando ya está dentro de él.
- **c. 122 → 123 (y 130 → 131, 138 → 139)**: cuando la derecha toma el sujeto, empieza por la tercera
  (la4, si♭4, re♭5) y no por la fundamental, porque la nota de arriba de las semicorcheas sube un grado
  hasta ella (sol → la, la → si♭, do → re♭). El relevo de manos se hace dentro de una línea.
- **c. 126 y c. 134**: un compás en cuña cromática (las voces de arriba se abren por semitonos sobre un
  bajo fa–mi♭–re–fa♯, o sol–sol♭–fa–la) lleva a cada nueva entrada: sol menor y si♭.
- **c. 156 → 157**: escala desde re6 sobre la pedal de do2 y el conclusivo en *fp*, como en c. 22 → 23,
  ahora en fa. La misma costura en el mismo sitio de la forma.

## 6. Tensión y cima

- **Dos zonas de tensión**: el desarrollo 2 (83–100) y el clímax de la reexposición (139–156).
- **El desarrollo 2 tensa con la armonía, el ritmo y el registro hacia abajo**: un *sf* cada compás, dos
  voces que se pisan, un bajo que va por quintas hacia los sostenidos (fa m → do m → sol m → re m) y un registro que baja: el bajo, de fa4 (c. 83) a la1 (c. 95), más de
  tres octavas, y la voz de arriba, de do6 (c. 85) a la4. El remanso (101) salta de golpe
  dos octavas arriba.
- **Por qué el clímax está en la reexposición**: el desarrollo ha gastado la modulación; la reexposición
  tiene que quedarse cerca de fa. Beethoven lleva el sujeto al lado de la subdominante (sol menor, si♭,
  si♭ menor), el color más oscuro de la obra, y construye ahí la mayor tensión sin salir de la órbita de
  la tónica.
- **El clímax (139–156)**: la cabeza en octavas quebradas en si♭ menor, *p*, *cresc.*; luego baja en
  secuencia (re♭–do, si♭–la♭, sol♭–fa, 144–146) y en 147, *f*, sube en octavas por terceras (fa–la♭,
  sol–si♭, la♭–do, la–do, si♭–re♭, do–mi♭); *ff* en 151; sexta aumentada en 152 (re♭ abajo, si arriba) y
  dominante en 153. Pero esa dominante se abandona: 153–155 encadena séptimas por quintas (do⁷, fa⁷, si♭)
  con el *sf* en la séptima, y arriba la cabeza salta un tritono cada compás (si–fa, mi–si♭, la–mi♭). El
  bajo baja a la1 y sube por semitonos (la1–si♭1–si1) a do2: segunda llegada a la dominante, más grave y
  más fuerte (156). **Por qué dos llegadas**: la primera dominante llega demasiado pronto para un
  clímax de 18 compases; abandonarla alarga la tensión con material que ya está en marcha.
- **Dónde cae**: 147–156 es el 70–78 % de la segunda parte; en la obra desplegada, el 49–52 % y, en la
  repetición, el 88–91 %.
- **Fa6 no se reserva** (c. 15, 75, 135, 141–143, 152, 175, 177); **el suelo sí**: la exposición no baja de
  do2, el desarrollo y el clímax llegan a la1, y fa1 solo suena en el último acorde (181). La cima del
  clímax es la combinación de *ff*, registro abierto y la sexta aumentada.

## 7. Final

- **No hay coda aparte**: el conclusivo hace de coda. En el grave (157–164) y luego dos octavas arriba,
  con la cabeza en la izquierda y la línea del remanso dentro de la derecha (165–172), *cresc.* **Por
  qué**: el material de cierre ya está asociado al final por la exposición; basta subirlo para que sea
  apoteosis.
- **La célula cadencial baja por registros**: fa–mi–re–do | si♭–la–sol–do, dos veces en la izquierda
  (173–176, la segunda una octava más grave), en octavas desde fa6 (177–178) y, *ff*, una octava más abajo
  (179–180). Acaba en fa1–fa2 con fa3–fa4 (181). **Por qué al revés de lo obvio**: el *ff* llega mientras
  la línea baja; la cadencia es un descenso del techo fa6 al suelo fa1, y el suelo no se había tocado en
  toda la obra.
- **El bajo final**: do2–do2–re2–mi2 → fa1 (180–181), la misma subida con que el bajo entró en la
  reexposición (do2–re2–mi2 → fa2, 118–119), ahora una octava más abajo.
- **Rima**: la obra empieza con el sujeto en el bajo solo y acaba en el bajo más grave, con un acorde de
  un tiempo y silencio, el gesto seco que cierra la exposición (c. 32). La exposición se cerraba así en
  *p*; la obra, en *ff*.

## 8. La mano izquierda

- **Voz de fuga** (1–8, 119–122, 127–130, 135–138): la mano que empieza la obra y la reexposición.
- **Terceras con el contrasujeto dentro** (9–14) y **acordes y octavas que laten** (15–22): la homofonía
  y el motor.
- **Pedal con la cabeza dentro** (23–30, 101–108, 157–172): nota grave tenida y, encima, la nota repetida
  del sujeto. El acompañamiento canta la célula; por eso el cierre suena al mismo tema.
- **Socio en canon** (73–81), **bajo de blancas por quintas** (83–94): la izquierda primero imita y luego
  dirige la ruta tonal, una blanca por compás, bajando de registro.
- **Espejo de la derecha y escala que baja dos octavas** (109–117), **semicorcheas del segundo grupo**
  (123–125, 131–133) y **terceras quebradas** (139–146).
- Unos 50–60 compases de socio de los ~150 escritos, más de un tercio: en esta obra la izquierda es una
  voz más, no un acompañamiento.

## 9. Tres trucos de oficio

1. **La anacrusa como bisagra.** Las dos casillas ponen una corchea en el sitio de la anacrusa del
   sujeto: do (c. 32) y mi♭ (c. 64). Técnica: abrir el desarrollo cambiando una sola nota en un sitio que
   el oyente ya conoce.
2. **En la reexposición, el segundo grupo hace de contrapunto del primero**, en contrapunto doble y hacia
   la subdominante (119–138), con las semicorcheas arrancadas dos compases antes (117) para que la
   costura no se oiga. Técnica: comprimir una reexposición superponiendo dos ideas ya oídas.
3. **Desarrollar en contrapunto doble con una célula de un compás, sobre un bajo por quintas** (83–93). En
   cada par de compases (V–i) una voz hace el giro y la otra sostiene la sensible o la séptima, que
   resuelve; el par siguiente invierte los papeles, y el bloque de cuatro compases se transporta una
   quinta. Técnica: el motivo trabaja arriba, la armonía la decide el bajo, y la inversión de voces da
   variedad sin material nuevo.

Un cuarto: **un material quieto que cambia de función según el registro.** El conclusivo cierra la
exposición en el grave (23), da el respiro del desarrollo en re mayor y en el agudo (101) y hace de coda
en dos registros (157, 165).

## 10. Por qué es redonda

Todo sale de un compás: la nota repetida y la caída de cuarta. La exposición lo presenta como fuga y lo
usa para subir del grave al techo; el desarrollo lo trocea en canon y en contrapunto doble; la
reexposición lo pone en el bajo con su contrapunto encima y lo convierte en clímax en octavas quebradas.
Las sorpresas son de una nota (la bisagra mi♭, el re mayor tras la dominante de re menor), la única línea
nueva (103–104) se reaprovecha hasta el final, y el clímax llega tarde, cuando el oyente creía resuelto
todo. El final no añade nada: el conclusivo y una escala de cuatro notas que baja del techo a un suelo
que la obra no había pisado.

## 11. Preguntas de discriminación

1. **La segunda casilla (c. 64) pone do, como la primera, y el desarrollo empieza en fa.** El oyente ha
   oído dos veces que esa corchea trae el tema en fa; una tercera vez sonaría a exposición de más, y el
   desarrollo tendría que modular a la vista. Con mi♭, la sorpresa ocurre en el sitio exacto de lo
   conocido. *Eje: forma (bisagra) y color. Seguro.*
2. **La reexposición (c. 119) repite c. 5–8: el sujeto arriba con el contrasujeto abajo, sin las
   semicorcheas, y la retransición acaba con una pausa en la dominante.** Es lo que haría un compositor
   correcto: reexponer el tema como se expuso. Se pierden la capa nueva, la costura invisible de 117–119
   y la compresión de los dos grupos; el segundo grupo tendría que volver aparte y la reexposición
   duraría más con menos interés. *Eje: textura y regreso. Probable.*
3. **El final (179–181) sube en lugar de bajar: la última vuelta de la célula, *ff*, en fa6–fa5, y el
   acorde final en el agudo.** Es el final brillante obvio de un *Presto*. Se pierden la rima con el
   cierre grave de la exposición, la subida do–re–mi → fa del bajo (que remite a 118–119) y el único
   fa1 de la obra: el suelo reservado no se tocaría nunca. *Eje: registro y llegadas. Probable.*

## 12. Lo bueno frente a lo correcto

| Compás | Qué hace Beethoven | Lo correcto pero mediocre | Por qué es mejor |
|---|---|---|---|
| 5–8 | Segunda entrada en la octava; el contrasujeto modula con un si♮ | El tema arriba con acordes de acompañamiento y un puente para ir a do | La textura sigue a dos voces y la modulación ocurre dentro de la línea |
| 15 | Fa6 *sf*, el fa5 anterior una octava arriba, como séptima de la dominante | Seguir la secuencia hacia arriba (sol5, la5) hasta una cadencia | Cima por registro y por disonancia, sin gastar alturas; corta la secuencia por sorpresa |
| 23–30 | Cierre en el grave, *fp*, con la cabeza en el acompañamiento | Un tema conclusivo brillante en el agudo | Contraste con lo anterior y unidad de material; deja el agudo y el *f* para la bisagra (64) |
| 83–93 | El giro en contrapunto doble, pares que intercambian las voces, sobre un bajo que baja de registro | El sujeto entero en secuencia, subiendo un tono cada vez | Cada compás tiene un *sf* y una disonancia que resuelve; la tensión crece hacia abajo y deja el agudo para el remanso |
| 101 | Re mayor *p* con el bajo del conclusivo y una línea nueva | Seguir en re menor, o un tema nuevo | El remanso reutiliza material y cambia la luz sin modular; su línea nueva alimenta la retransición y la coda |
| 117–138 | Las semicorcheas empiezan antes que el sujeto y luego lo acompañan, hacia la subdominante | Pausa en la dominante y la exposición transportada a fa | El regreso se oye en movimiento; comprime y oscurece sin salir de la tónica |
| 153–156 | La dominante se alcanza, se abandona por séptimas en quintas y se recupera desde el grave | Sexta aumentada → V → tema conclusivo | Dos llegadas a la dominante, la segunda más fuerte; el clímax dura lo que necesita |
| 173–181 | La célula cadencial baja por registros hasta fa1, *ff* | Una escala final que sube a fa6 y acordes de tónica en el agudo | El *ff* contra la dirección; el final rima con el cierre grave de la exposición y estrena el suelo |

## 13. Lo que solo se ve leyendo despacio

- **El esqueleto del sujeto.** Las notas de comienzo de compás del sujeto (fa, la, do) son un arpegio. El
  desarrollo empieza con solo ese esqueleto, alargado a cuatro notas (la♭–do–mi♭–sol, c. 65–68), con el
  ritmo del giro en cada compás. Es el tema sin su tartamudeo.
- **El cierre canta el sujeto y su inversión a la vez.** En c. 24 la izquierda toca do3–do3–do3–sol2 (la
  cabeza: nota repetida y cuarta que baja) y la voz de arriba de la derecha, sol3–sol3–sol3–do4 (nota
  repetida y cuarta que sube). Lo mismo en fa (157–158) y en re (105–106). La exposición acaba, de oído,
  con un acompañamiento; de hecho, con el tema en espejo.
- **La única línea nueva se aprovecha tres veces.** El remanso estrena una figura (la5–si5–do♯6–re6 |
  mi6–do♯6–re6–mi6, c. 103–104). La retransición la pone en secuencia (109–113: la–la–si–do | re–si–do–re,
  sol–sol–la–si♭ | do–la–si♭–do), con la izquierda en espejo exacto (re–do–si–la | sol–si–la–sol) y una voz
  interior que baja por semitonos. Y vuelve como voz interior del conclusivo final (do5–re5–mi5–fa5 |
  sol5–mi5–fa5–sol5, c. 167–168 y 171–172).
- **La oscilación la–sol♯.** Nace en las semicorcheas de la exposición (la5–sol♯5, c. 21, *f*), se hace
  blancas con *sf* en el desarrollo (sol♯4–la4, 94–98) y vuelve sola, *p*, a la altura de c. 21
  (la5–sol♯5, 99–100), como puente al re mayor. La figura más anónima de la exposición se convierte en la
  puerta del remanso.
- **El clímax es la tercera entrada de la derecha.** En la reexposición la derecha toma el sujeto
  empezando por la tercera: la4 (c. 123), si♭4 (c. 131). En c. 139 le toca otra vez, en si♭ menor: re♭5,
  si♭–si♭, fa (la cabeza), ahora en octavas quebradas y *p*. El clímax no empieza con material nuevo: es
  la entrada siguiente, transformada. Y en 152–154 la caída de cuarta de la cabeza se vuelve un salto de
  tritono hacia arriba con *sf* (si–fa, mi–si♭, la–mi♭).
- **La célula cadencial rellena la cuarta del sujeto.** El sujeto cae fa → do de golpe (c. 1); la cadencia
  final baja fa–mi–re–do por grados (173–180). El primer intervalo de la obra, hecho escala, es el último
  gesto.
- **Tres anacrusas en el bajo**: do3 → fa3 (c. 1), do2–re2–mi2 → fa2 (118–119, *ff*) y do2–re2–mi2 → fa1
  (180–181, *ff*). El mismo sitio, la misma nota de partida, cada vez más grave.
