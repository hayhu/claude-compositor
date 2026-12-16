# Bach: Sonata para violín y clave n.º 4 BWV 1017, I. Largo (Siciliano)

> Fuente: `repertorio/corpus/bach-bwv1017-1.ly` · corpus: `bach-bwv1017-1` · leída el 14-12-2026

## 1. Identidad

- **Autor y obra**: Johann Sebastian Bach, Sonata IV en do menor BWV 1017 (hacia 1720), 1.er
  movimiento. La fuente lo titula «*Largo*» y «*Siciliano*». Violín y clave **obligado**: las dos
  manos del clave están escritas por Bach, no hay bajo cifrado. Edición Breitkopf 1860 (Bach-Ausgabe
  IX), en Mutopia (Ryan Prince).
- **Carácter**: siciliana lenta, lamentosa, en menor. No hay ninguna dinámica escrita.
- **Tempo y compás**: *Largo*, 6/8. El corpus toma ♩ ≈ 40 (la negra con puntillo, ≈ 27): mucho más
  lenta que la de Fauré.
- **Compases**: la edición tiene 36 (16 + 20; las dos casillas de c. 16 cuentan como uno). Las dos
  mitades llevan repetición; la primera con `\repeat volta` y casillas, la segunda con barras
  (`.|:-|`, `:|.`). Tocada entera: 72 compases.
- **El texto tiene 52 y está roto** (ver incidencias): el envoltorio despliega la repetición del
  violín pero no la del clave, que no la tiene escrita. Desde c. 17 el violín va 15 compases por
  detrás del clave, y en c. 38–52 el violín suena solo. Lo correcto es: c. 1–16, primera mitad;
  c. 17–32, su repetición (c. 32 es la 2.ª casilla); c. 33–52, segunda mitad, sin su repetición. **Cito
  por el texto** para el violín; para el clave de c. 33–52 he leído los c. 18–37 del texto, que son
  los suyos (texto del clave = texto del violín − 15).
- **Duración**: unos 3 min 55 s con el texto (52 c.); 5 min 25 s con las dos repeticiones.
- **Tonalidad**: do menor. Primera mitad: do m → mi♭ (c. 12) → sol (c. 16). Segunda: sol7 → do m →
  fa m → si♭ m → … → do m.

## 2. Mapa

| Sección | Compases | Función | Tonalidad | Qué es |
|---|---|---|---|---|
| a | 1–4 | inicio, apretado (1) | do m → fa m | La cabeza en i y en iv; el bajo baja de do3 a do2 |
| a′ | 5–8 | inicio (2) | do m | Cadencia débil en c. 6; subida en síncopas (c. 7); la♭4 tenido (c. 8) |
| b | 9–12 | medio (3) | → Mi♭ | Do6, la cima de la mitad (c. 9); el sol♭ (c. 10–11); mi♭ tenido (c. 12) |
| c | 13–16 | final (2) | → sol | Síncopas con fa♯ (c. 13–15); acaba en sol mayor (c. 16) |
| (repetición) | 17–32 | | | El signo; c. 32 es la 2.ª casilla |
| d | 33–36 | medio (3) | sol7 → do m → do7 → fa m | La cabeza invertida sobre V7, y en secuencia una cuarta arriba |
| e | 37–40 | medio, lejano (4) | si♭ m → fa m | La cima, re♭6 (c. 38–39); fa5 tenido (c. 40) |
| f | 41–44 | retransición (4) | → V | El bajo sube cuatro compases; el violín a do6 (c. 42); semicadencia (c. 44) |
| g | 45–48 | final (2) | do m | c. 13–16 una quinta abajo; cadencia perfecta (c. 48) |
| coda | 49–52 | final (3) | do m | c. 7 literal, la napolitana (c. 50), el bajo de c. 1–4 |

Binaria con frases de cuatro compases, sin regreso del tema: la segunda mitad empieza con la cabeza
invertida y acaba con el final de la primera en la tónica, más una cola de cuatro compases.
**Por qué así**: en un movimiento lento barroco la unidad no la da un tema que vuelve, sino un
bajo, una textura que no cambia y unas rimas entre finales (§4).

**Frente a las otras dos sicilianas del corpus**:

| | Fauré, op. 78 | Schumann, op. 68 n.º 11 | Bach, BWV 1017 |
|---|---|---|---|
| Ritmo | negra–corchea sobre un arpegio | negra–corchea sobre una nota repetida | corchea con puntillo–semicorchea–corchea, con un salto de sexta hacia arriba |
| Forma | rondó lírico, A cuatro veces, coda | *da capo* con trío | binaria con repeticiones, sin regreso del tema |
| Quién canta | el violonchelo; el piano canta el 17 % y el violonchelo hace de bajo | dúo homorrítmico, sin bajo | siempre el violín; el clave nunca toma la melodía |
| Acompañamiento | bajo arpegiado y acordes a contratiempo | díadas en clave de sol | tres capas fijas: semicorcheas (m.d.), corcheas (m.i.), el puntillo (violín) |
| Bajo | una línea desde sol2 | aparece solo en las cadencias | una escala que baja por grados, una nota cada medio compás |
| Tónica | 77 % | inestable; acaba en mi menor | cerca de la mitad: la obra viaja |
| Final | cadencia evitada y coda | literal, en la dominante menor | cadencia perfecta y una cola sobre el bajo del comienzo |
| Dinámica | *pp*–*f* | *p*/*f* en las cadencias | ninguna escrita |

Las tres comparten el ritmo cojo y el carácter pastoral o triste, y nada más. Fauré y Schumann
construyen con un tema que vuelve; Bach, con un bajo que baja.

## 3. El tema

- **La cabeza** (c. 1): sol4 con puntillo, salto de sexta menor a mi♭5, y bajada por grados re5–do5–
  si4–do5, hasta la sensible y de vuelta. c. 2: do5 tenido y un silencio. **Por qué se recuerda**: el
  salto hacia arriba y la bajada lenta son el gesto del lamento; la sexta menor es el intervalo más
  expresivo que cabe en el ritmo de siciliana.
- **La frase**: c. 1–2 y c. 3–4, la cabeza en do menor y luego en fa menor (do5 → la♭5, sol5–fa5–mi5–
  fa5), cada una con su nota larga (do5 en c. 2, fa5 un compás entero en c. 4). 2 + 2, una cuarta
  arriba. La frase no cadencia: c. 4 acaba en fa menor sobre do2.
- **Cima**: la♭5 en la frase (c. 3); do6 en la primera mitad (c. 9); re♭6 en la obra (c. 38–39).
  El techo sube por mitades.
- **El bajo es el tema de verdad**: do3–si♭2–la♭2–sol2–fa2–mi♭2–re2–do2, una nota cada medio compás
  (c. 1–4). Una octava entera de escala que baja, bajo la cabeza. El violín sube (sol4 → la♭5) y el
  bajo baja: la frase se abre en abanico.
- **La nota tenida cada cuatro compases**: fa5 (c. 4), la♭4 (c. 8), mi♭5 (c. 12), si4 (c. 16); en
  la segunda mitad, la♭5 (c. 36), fa5 (c. 40), do5 (c. 48 y c. 52). Es la respiración del violín, y
  marca la frase de cuatro compases sin una sola cadencia fuerte.

## 4. Qué vuelve y cómo

| Regreso | Compases | Clase | Qué cambia y por qué |
|---|---|---|---|
| La cabeza en iv | 3 | transportada | c. 1 una cuarta arriba, en fa menor |
| Repetición | 17–32 | literal (signo) | No es un regreso compuesto |
| La cabeza invertida | 33, 35 | variada | Re5–si4–sol4: el salto va hacia abajo, sobre sol7; c. 35, lo mismo una cuarta arriba (do7 con re♭: novena menor) |
| La nota larga de c. 4 | 40 | literal | Fa5 un compás entero, ahora sobre fa menor en estado fundamental |
| El final de la primera mitad | 45–48 | transportado | c. 13–16 una quinta abajo: lo que llevaba a sol lleva ahora a do |
| c. 7 | 49 | literal | Violín y bajo iguales; la mano derecha una octava más grave |
| c. 11 | 51 | transportado medio tono | Sol♭5–fa5–sol♭5–la♭5 se vuelve fa♯5–mi5–fa♯5–sol5 |
| El bajo de c. 1–4 | 48–52 | literal casi entero | Do3–si♭2–la♭2–sol2–fa2–mi♭2–re2 … do2 |

Solo un compás es literal (c. 49), más el signo de repetición. **Por qué no hace falta más**: la
repetición barroca está en el nivel de la mitad (cada una suena dos veces), y lo que el oído sigue
es la textura, que no cambia en 36 compases, y el bajo que baja. Contra `obra-completa.md` §4: en
este género la cifra de compases literales no mide nada; el regreso de una mitad entera por el signo
cubre la necesidad de lo ya oído.

## 5. Costuras

- **La nota larga es el pivote.** La frase acaba en una nota tenida y la siguiente empieza en ella:
  fa5 (c. 4) → fa5 (c. 5); la♭4 (c. 8) → la♭4 y su octava, la♭5 (c. 9); mi♭5 (c. 12) → mi♭5
  (c. 13); la♭5 (c. 36) → la♭5 (c. 37); do5 (c. 48) → do5 (c. 49). Ninguna costura tiene un hueco:
  el violín no corta nunca entre frases.
- **c. 12 → 13**: el mi♭5 se queda tres armonías: mi♭ mayor (consonante), sol7 sobre re (novena
  menor contra el bajo) y do menor (c. 13, consonante otra vez). La tonalidad relativa recién ganada
  se pierde sin que el violín se mueva (gramática §11).
- **c. 16 → 33 (entre las mitades)**: la primera mitad acaba en sol mayor (si4 tenido). La segunda
  empieza sobre ese sol con la séptima añadida (fa en el clave) y la cabeza invertida (re5–si4–sol4):
  el sol pasa de llegada a dominante.
- **c. 44 → 45**: semicadencia en sol (si4–la4–sol4 tenido), y en seguida el bloque de c. 13–16 en
  do: sol4–si4–do5. La retransición dura cuatro compases y su última nota es la primera del bloque.
- **c. 48 → 49**: la cadencia perfecta en do (c. 48) no cierra: su do5 tenido arranca la cola con
  c. 7, y el bajo vuelve a do3 para bajar otra vez la escala.

## 6. Tensión y cima

- **La cima, re♭6** (c. 38 y c. 39, hacia el 73 %; el 64 % de la edición sin repetir), sobre si♭ menor
  en primera inversión, la región más lejana (iv de iv). Re♭ es además el 2.º grado rebajado de do
  menor: la nota napolitana. Llega por grados (si♭5–do6–re♭6), sin salto.
- **La única subida del bajo**: c. 41–44, de si♭2 a sol3 por grados, mientras el violín sube de re5
  a do6 en síncopas (c. 41–42) y luego cae a sol4. Todo el resto de la obra el bajo baja. Es el
  punto de más tensión direccional, y lleva a la semicadencia de c. 44 (85 %).
- **Ejes**: registro (re♭6), armonía (si♭ menor; la novena menor de c. 35) y dirección del bajo.
  No hay dinámica, y la densidad no cambia nunca: tres capas de principio a fin. **Por qué**: con
  la textura fija, la intensidad solo puede venir de la armonía y del registro; Bach coloca los dos
  picos (re♭6 y la subida) en compases distintos, uno tras otro.
- **La cima vuelve como color**: el re♭ reaparece en c. 50, como acorde napolitano (fa–la♭–re♭ en el
  clave, re♭5 en el violín), en la cola. La nota del clímax es el color de la cadencia final
  (gramática §14).

## 7. Final

- **La cadencia fuerte (c. 47–48)**: iiø6–V–i (fa2–do3–re3, sol2–si2–sol3, do3), con el violín
  re4–fa4–la♭4–sol4–mi♭5 → do5 tenido. Es la primera vez que el do5 cae en el tiempo fuerte, un
  compás entero, sobre do3. En c. 6 el do5 llegaba en la segunda mitad del compás, con el bajo ya
  en si♭2: una cadencia cubierta por la escala que seguía bajando.
- **La cola (c. 49–52, 8 %)**: c. 7 literal; c. 50, la napolitana (re♭5 sobre fa–la♭); c. 51, el
  giro de c. 11 medio tono más bajo; c. 52, do5 tenido en el violín y en el clave, y el bajo que cae
  a do2. Acaba en menor: la mano izquierda tiene mi♭.
- **La rima está en el bajo**: los c. 48–52 repiten la escala de c. 1–4 (do3–si♭2–la♭2–sol2–fa2–mi♭2–
  re2), con un último paso retrasado (mi♭2–sol2) antes de do2. La obra acaba con el bajo con el que
  empezó. No hay *ritardando* ni calderón escritos.

## 8. El acompañamiento: el clave obligado

- **Tres capas que no cambian**: la mano derecha en semicorcheas (12 por compás), la izquierda en
  corcheas (acordes partidos: la primera de cada tres es el bajo), el violín en el ritmo de
  siciliana. La mano derecha solo para al final de cada mitad (c. 16, 32, 52).
- **La figura de la mano derecha**: casi siempre un arpegio que sube y baja (do4–mi♭4–sol4–do5–sol4–
  mi♭4, c. 1); en algunos compases, escalas (c. 9, c. 13–14). Contiene las notas que el violín canta
  (sol, mi♭, do en c. 1): el mismo acorde a tres velocidades.
- **Quién canta**: el violín, siempre. El clave nunca toma la cabeza ni imita la melodía. Su única
  respuesta motívica es el fa♯–sol del violín, que la mano derecha recoge medio compás después
  (c. 13) o anticipa (c. 14).
- **Por encima del violín**: la mano derecha sube por encima del violín sobre todo cuando el violín
  tiene la nota larga (c. 6–8, hasta do6 y la♭5 sobre do5 y la♭4; c. 10, 12, 16, 34, 40). La voz más
  aguda pasa al clave justo cuando el violín respira, y el oído no pierde el movimiento.
- **El bajo**: una escala que baja por grados durante casi toda la obra: do3 → do2 (c. 1–4); do3 →
  re3 (c. 6–9, con un salto de octava en fa); mi♭3 → sol2 (c. 12–16). Sube solo para ir a mi♭
  (c. 10–11, la♭2–la2–si♭2) y en la retransición (c. 41–44).

**Frente a Fauré**: allí el piano canta el 17 % y el violonchelo baja a hacer el bajo. Aquí los
papeles no se cambian nunca. El clave es socio por el movimiento, no por el tema: es la mitad del
sonido y nada de la melodía. Es una tercera vía entre el acompañamiento y el dúo.

## 9. Tres trucos de oficio

1. **El bajo que baja la escala, una nota cada medio compás.** Una octava en cuatro compases (c. 1–4),
   y cuando llega abajo, se reinicia arriba (c. 5–6, c. 12). Técnica: en un lento, dar la dirección
   con un bajo por grados y dejar que la melodía haga gestos cortos encima; guardar el bajo del
   comienzo para el final (c. 48–52).
2. **La nota tenida cada cuatro compases, pivote de la frase siguiente.** El violín se para un
   compás (c. 4, 8, 12, 36, 40, 48), la armonía cambia debajo y el clave sube por encima; la frase
   siguiente empieza en la misma nota. Técnica: articular las frases sin cadencias ni silencios.
3. **El final de la primera mitad, una quinta abajo, cierra la segunda; y después, una cola con el
   color de la cima.** c. 13–16 → c. 45–48, y c. 49–52 con la napolitana (re♭, la nota de c. 38).
   Técnica: la rima binaria y, tras ella, una cola sin material nuevo que recoge el color más lejano.

## 10. Por qué es redonda

Un bajo que baja, una cabeza que sube una sexta y una textura de tres capas que no se rompe en 36
compases. La primera mitad va lejos sin cadenciar fuerte (mi♭, sol); la segunda invierte la cabeza,
llega a lo más lejano (si♭ menor, re♭6), sube el bajo por única vez y cierra con el final de la
primera mitad en la tónica. La cola devuelve el bajo del comienzo con el color de la cima. No hay
una sola nota de material nuevo después del 85 %.

## 11. Preguntas de discriminación

1. **El bajo de c. 1–4 en acordes en estado fundamental, do–fa–sol–do (i–iv–V–i), un acorde por
   compás.** La frase perdería su dirección: el fa5 tenido de c. 4 flotaría sobre un acorde quieto y
   el lamento sería un acompañamiento. Y la cola (c. 48–52) no tendría con qué rimar. *Eje: textura y
   forma. Seguro.*
2. **La cima (c. 38) en do6, sin re♭.** La segunda mitad tendría el mismo techo que la primera
   (c. 9), no tocaría su región más lejana, y la napolitana de c. 50 no recordaría nada. *Eje: color
   y registro. Probable.*
3. **La obra acaba en c. 48, con la cadencia perfecta, sin la cola.** El final sería brusco, el bajo
   no volvería a su escala y la cadencia más fuerte quedaría sin confirmar. *Eje: final y llegadas.
   Probable.*

## 12. Lo bueno frente a lo correcto

| Compás | Qué hace Bach | Lo correcto pero mediocre | Por qué es mejor |
|---|---|---|---|
| 1–4 | El bajo baja una octava por grados bajo la cabeza | i–iv–V–i con un acorde por compás | La frase se abre en abanico (el violín sube, el bajo baja) y tiene dirección sin cadencia |
| 3 | La cabeza repetida en fa menor, una cuarta arriba | Repetirla en do o llevarla a la dominante | La sexta llega a la♭5 (♭6̂) y la frase se abre en vez de cerrarse |
| 4, 8, 12 | Un compás entero de nota tenida; cambia la armonía debajo | Siciliana continua, compás tras compás | El violín respira, el clave habla y la frase de cuatro compases se oye |
| 12–13 | Mi♭5 tenido sobre mi♭, sol7 y do m | Cambiar de nota con cada acorde | La disonancia nace de una nota que no se mueve |
| 33 | La segunda mitad abre con la cabeza invertida sobre V7 | La cabeza literal en sol | Rima y contraste a la vez; el sol ya es dominante |
| 38 | Re♭6 sobre si♭ menor | Do6 otra vez, en la región de la tónica | El punto más lejano y la nota que la cadencia recordará |
| 41–44 | El bajo sube por única vez, cuatro compases | Mantener la escala que baja | La excepción es la tensión: lleva a la dominante |
| 49–52 | Cola: c. 7, la napolitana y el bajo de c. 1–4 | Acabar en c. 48 o una coda con un tema nuevo | El final rima con el comienzo y con la cima, sin nada nuevo |

## 13. Lo que solo se ve leyendo despacio

- **Cuatro bajadas de escala.** El bajo de la primera mitad baja tres veces desde arriba (c. 1–4,
  6–9, 12–16), y la cuarta es la cola (c. 48–52). La obra es, por debajo, una escala de do menor
  repetida.
- **c. 51 es c. 11 medio tono más bajo**, y su sentido cambia: sol♭5 era un color oscuro en mi♭; fa♯5
  es la sensible de sol, la dominante. El mismo giro, a un semitono, pasa de oscurecer a empujar.
- **El salto de la cabeza se invierte al cruzar la doble barra**: sexta hacia arriba (sol4–mi♭5,
  c. 1) y arpegio hacia abajo (re5–si4–sol4, c. 33). Las dos mitades empiezan con el mismo ritmo y
  el gesto al revés.
- **El clave contiene la melodía.** En c. 1 la mano derecha arpegia do–mi♭–sol, las notas del violín
  (sol4, mi♭5, do5); la mano izquierda, las mismas en corcheas. El acorde suena a tres velocidades
  y la melodía sale de él.
- **El techo sube por mitades**: la♭5 (c. 3), do6 (c. 9), re♭6 (c. 38). Cada récord cae en una
  frase distinta, y el último, en la región más lejana (gramática §18).
- **El suelo no se guarda**: do2 suena ya en c. 4 y vuelve en el último compás. En esta obra el
  registro grave no es un acontecimiento; es la meta de cada bajada.
