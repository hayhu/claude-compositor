# Händel: Sonata para violín y bajo continuo HWV 370, IV. Allegro (bajo realizado)

> Fuente: `repertorio/corpus/handel-hwv370-4.ly` · corpus: `handel-hwv370-4` · leída el 14-12-2026

## 1. Identidad

- **Autor y obra**: Georg Friedrich Händel (atribuido), Sonata en fa mayor HWV 370, 4.º movimiento,
  *Allegro*. Violín y bajo continuo, en la edición Peters de **Hans Sitt** (Mutopia, Felix Hammer):
  el bajo cifrado está realizado para piano. Fuera de la partitura, y sin comprobar aquí: el
  catálogo HWV da esta sonata como de autoría dudosa.
- **Lo que es de quién**: el violín y la mano izquierda son la sonata (la línea del solista y el
  bajo del continuo); la **mano derecha es de Sitt**. La partitura no permite saber si Sitt retocó
  también el bajo o el violín (por ejemplo, los acordes finales del violín, c. 52). Ver §8.
- **Carácter**: giga. Compás de 4/4 con tresillos de corcheas casi continuos: se oye en 12/8. La
  edición escribe también corcheas con puntillo y semicorchea contra los tresillos; cómo se tocan
  (la costumbre barroca las asimila al tresillo) no está en la partitura, y el MIDI las toca tal
  cual.
- **Tempo**: *Allegro*. El MIDI de la fuente va a ♩ = 115; el corpus toma ♩ ≈ 132. La única
  dinámica es un *f* al empezar, en el piano (de Sitt).
- **Compases**: 52 en el texto, con la anacrusa dentro de c. 1. **Las repeticiones no están
  desplegadas** (el `corpus.toml` dice que sí): las barras `:..:` (c. 20) y `:|.` (c. 52) son tipos
  de barra. Tocada: 104 compases.
- **Duración**: 1 min 35 s sin repeticiones; unos 3 min 10 s con ellas, a ♩ = 132.
- **Tonalidad**: fa mayor; la primera parte va a do (V); la segunda pasa por re menor (vi), sol
  menor (ii) y un color de fa menor (c. 46).

## 2. Mapa

| Sección | Compases | Función | Tonalidad | Qué es |
|---|---|---|---|---|
| 1.ª parte, a | 1–4 | inicio, apretado (1) | Fa | La célula sube un grado por compás (fa5 → sol5 → la5 → si♭5) |
| a′ | 5–8 | inicio → final (1–2) | Fa → Si♭ → Fa | Fragmentación en medios compases; cadencia perfecta en fa (c. 8) |
| b | 9–12 | medio (3) | → Do | Escalas que bajan, en secuencia (la5, sol5, fa5); cadencia en do (c. 12) |
| c | 13–16 | medio (2) | Do | La célula en do, que sube; sol4 como pedal del violín |
| b′ | 17–20 | final (2) | Do | Las escalas que bajan; cadencia en do con trino (c. 20) |
| 2.ª parte, d | 21–24 | medio (3) | Do → Fa | La cabeza en do y en fa (primera inversión), como eslabones |
| e | 25–28 | medio (4) | → re m | Puntillos en el violín, tresillos en el bajo; cadencia en re menor (c. 28) |
| f | 29–32 | medio (4) | ciclo de quintas | Re7–sol, sol7–do, do7–fa, fa7–si♭ |
| g | 33–36 | retransición (3) | V de Fa | Pedal de do en el violín; semicadencia y el único silencio del violín (c. 36) |
| h | 37–40 | clímax (4) | sol m → Fa | Arpegios; la cima, re6 (c. 38) |
| i | 41–48 | final (2) | Fa (con fa m) | Bloque de 2 c. repetido (41–44); 1 c. tres veces, la central con la♭ (45–47); cadencia (c. 48) |
| b″ | 49–52 | cierre (1) | Fa | c. 17–20 una quinta abajo |

Binaria barroca: 20 compases y 32 (38 % y 62 %). La primera parte alterna la célula que sube y
las escalas que bajan, en bloques de 4 compases; la segunda viaja y acaba con el cierre de la
primera en la tónica. **Por qué así**: en una danza binaria, la forma la hacen el plan tonal y la
rima de los finales; los temas no «vuelven», se reaprovechan.

## 3. El tema

- **La anacrusa**: do5, una corchea, que salta una cuarta a fa5.
- **La célula** (c. 1): un tresillo de bordadura (fa–mi–fa), repetido, un tresillo un grado más
  arriba (sol–fa–sol) y do5–do5 con puntillo en el último tiempo. Cada compás repite la célula un
  grado más alto (c. 2 desde sol5, c. 3 desde la5) hasta que c. 4 da la vuelta (la5–si♭5–la5–sol5…).
  **Por qué se recuerda**: la bordadura es mínima y el do5 del final de cada compás es un ancla fija;
  lo que se oye es una subida por grados sobre una nota que no se mueve.
- **El pedal dentro de la melodía**: do5 en c. 1–4, siempre en el último tiempo, en puntillo. Es la
  dominante. El violín canta y, a la vez, mantiene su propio pedal: dos voces en una línea.
- **Frase**: 8 compases, frase-oración. c. 1–4, presentación (la célula y sus dos transportes);
  c. 5–8, continuación: medios compases (fa–mi–fa / do5, fa–mi–fa / fa4, c. 5), el mi♭5 que lleva a
  si♭ (c. 6) y la cadencia I6–IV–V–I en el bajo (la2–si♭2–do3–fa2, c. 8).
- **Cima de la frase**: si♭5 (c. 3–4). Ámbito: do5–si♭5, una séptima.
- **Bajo**: en la primera parte va en puntillos (fa3–la3–la3–fa3–do4–mi3, c. 1) y acaba cada compás
  con un tresillo de bordadura (mi3–re3–mi3, c. 1; fa3–mi3–fa3, c. 2). El bajo dice la célula
  mientras el violín sostiene el pedal.

## 4. Qué vuelve y cómo

| Regreso | Compases | Clase | Qué cambia y por qué |
|---|---|---|---|
| La célula en do | 13–15 | transportada y variada | Sube por grados dentro del compás (do–si–do, re–do–re, mi–re–do) y de compás a compás; el pedal es ahora sol4. Es la segunda entrada del tema, en la dominante |
| Las escalas | 17–19 | variadas | c. 17 = c. 10; c. 18 = c. 9 hasta la última nota; c. 19 baja desde re5. Cierran otra vez en do |
| La cabeza en do | 21–22 | transportada | c. 1–2 en do, tras la doble barra |
| La cabeza en fa | 23–24 | literal de melodía, otro bajo | c. 23 = c. 1 nota a nota, pero sobre la2 (fa en primera inversión); c. 24 se desvía en el 3.er tiempo (corcheas en lugar de tresillo) |
| El bloque | 43–44 | literal | c. 41–42 repetidos; el bajo sube una octava (fa2 → fa3) |
| El compás | 47 | literal | c. 45; entre los dos, c. 46 con la♭ |
| El cierre | 49–52 | transportado | c. 17–20 una quinta abajo (c. 51, una octava más alta de lo que daría el transporte). Visto de otro modo: c. 50 = c. 19 y c. 51 = c. 17, con si♭ por si |

El primer tema vuelve en la tónica al 44 % (c. 23), pero no es una reexposición: llega en primera
inversión, como segundo eslabón de una secuencia que empezó en do (c. 21), y en dos compases se va
a re menor. **Por qué**: en la binaria, volver al tema en la tónica a mitad de la segunda parte
cerraría la obra demasiado pronto. Händel lo toca y sigue; la vuelta de verdad es la del cierre
(c. 49–52), que no es el tema sino el final de la primera parte.

## 5. Costuras

- **c. 8 → 9**: la cadencia en fa (fa5, tiempo 3) lanza la frase siguiente con su propio puntillo:
  fa4 y la5 en semicorchea, que es ya la primera nota de las escalas de c. 9. No hay silencio: la
  llegada y la salida son el mismo gesto.
- **c. 12 → 13 y 20 → 21**: las dos cadencias en do acaban en negra, y la corchea con puntillo do4–
  sol4 (c. 12) o la corchea sol4 (c. 20) es la anacrusa de la célula. El tema entra siempre con una
  cuarta que sube, como en c. 1.
- **c. 24 → 25**: la cabeza en fa se rompe en la segunda mitad de c. 24 (corcheas la5–sol5–fa5–la5)
  y c. 25 cambia de ritmo: el violín pasa a puntillos y notas largas, y el bajo toma los tresillos.
  Cambian el ritmo de las dos voces y el registro del violín; el hilo es el tresillo, que no para.
- **c. 28 → 29**: cadencia en re menor (re4, tiempo 3) y, en el mismo compás, re5–mi5 en puntillo
  como anacrusa de la secuencia. Elisión (gramática §12).
- **c. 36 → 37**: el violín acaba en do5 con un silencio de negra, el único de la pieza, sobre la
  dominante. Es la cesura media de `obra-completa.md` §6, al 69 %. El piano rellena (mi4–do5 y
  sol4–do5–mi5, de Sitt); en el original, el bajo baja do3–re3–si♭2 y el violín entra con arpegios.

## 6. Tensión y cima

- **La cima, re6, suena una sola vez** (c. 38, 73 %), como primera nota de un arpegio de re7 tras la
  cesura de c. 36. Hasta entonces el violín no había pasado de si♭5 (c. 3–4, 7, 33–35, 39), salvo el
  do6 que la anuncia en c. 37. **Por qué ahí**: es el punto más lejano del plan, la dominante de sol
  menor, y llega con una figuración nueva (el violín arpegia en lugar de bordar). La subida se ha
  preparado con la pedal de do de c. 33–36, tres compases y medio sobre la dominante.
- **Ejes**: registro (re6, la única), armonía (V de ii, el fa♯ de c. 37–38), figuración (arpegios
  de dos octavas), y el silencio previo. No hay dinámica: la única es el *f* del editor al empezar.
- **El color del final**: la♭5 en c. 46 (88 %), en el violín y en el bajo (fa3–la♭3), entre dos
  compases iguales en fa mayor. Es el lado oscuro del plan, como el fa♯ de c. 37–38 era el lado
  claro: la segunda parte visita los dos extremos de fa mayor y luego cierra.

## 7. Final

- **Dos cadencias**: c. 48, cadencia perfecta en fa con fa5 en blanca con puntillo, la primera en la
  tónica desde c. 8; y c. 52, la final, con acordes del violín (sol4–si♭4–mi5, fa4–la4–fa5) y del
  piano.
- **El cierre es el de la primera parte**: c. 49–51 son c. 17–19 transportados una quinta abajo
  (c. 51 sube una octava para no bajar al registro grave). **Por qué**: es el «principio de sonata»
  en pequeño (`obra-completa.md` §7): lo que sonó en la dominante al acabar la primera parte suena
  en la tónica al acabar la segunda. El oyente reconoce el final como final porque ya lo oyó cerrar
  una vez.
- **Rima con el comienzo**: indirecta. Las escalas que bajan son la célula al revés (§13), y el
  pedal del violín, do5, es la nota con la que la obra empezó.

## 8. El acompañamiento: el bajo de Händel y el relleno del editor

**Lo que es de Händel (violín y bajo).**

- **El intercambio de ritmos.** Hay dos ritmos, el tresillo y el puntillo, y dos voces. En la
  primera parte, el violín toca tresillos y el bajo puntillos (c. 1–11). En las cadencias se
  cambian: el violín pasa a puntillos y el bajo baja en tresillos (c. 12: do3–si2–la2–sol2–fa2–sol2).
  En c. 25–32 el cambio dura ocho compases: el violín en puntillos y notas largas, el bajo en
  tresillos (si♭3–la3–si♭3–sol3…, c. 25; escalas que suben, c. 29–32). **Por qué**: el movimiento no
  se para nunca, pero la superficie se renueva sin una figura nueva.
- **El bajo dice la célula**: tresillos de bordadura al final de c. 1–2 (mi3–re3–mi3, fa3–mi3–fa3),
  mientras el violín tiene su pedal de do5.
- **Pedales en octavas**: fa♯3–re4 en puntillos (c. 37–38), mi3–do4 (c. 39–40), bajo los arpegios
  del violín.

**Lo que es de Sitt (mano derecha).**

- **Acordes en corchea con silencio** (c. 1–3, 9–11, 13–15): el relleno armónico normal de un
  continuo, en el registro do4–do5.
- **Ecos de la célula**: un tresillo de bordadura al final de cada compás (sol4–fa4–sol4 en c. 1,
  la4–sol4–la4 en c. 2), en décimas con el bajo, justo cuando el violín tiene el pedal.
- **Cadenas de retardos**: notas ligadas en c. 25–27 (fa4 → mi4, mi4 → re4) y c. 29–32 (re5, si4,
  do5, la4 ligados), contra los tresillos del bajo.
- **Una contramelodía lenta** en c. 37–43: do5–re5 / re5–do5–si♭4 / si♭4–do5 / do5–si♭4–la4, en
  síncopas, bajo los arpegios del violín.
- **Cuánto pesa**: la mano derecha casi nunca pasa por encima del violín. Pero convierte un
  continuo en una tercera voz con melodía propia. Es una realización del siglo XIX: el contrapunto
  de retardos y la contramelodía de c. 37–43 son de Sitt, no de Händel. **Al leer la obra para
  componer, hay que quitarla**: el modelo barroco es el dúo de violín y bajo, con el relleno debajo.

## 9. Tres trucos de oficio

1. **El pedal dentro de la melodía.** El violín acaba cada compás en la misma nota, con puntillo
   (do5 en c. 1–4, sol4 en c. 13–15, do5 en c. 33–35): una segunda voz fija dentro de la línea, que
   ancla la secuencia y hace de dominante sin el bajo. Técnica: en un tema que sube por grados,
   repetir una nota fija al final de cada unidad.
2. **La primera parte como ola: la célula sube, las escalas bajan.** c. 1–3 suben un grado por
   compás; c. 9–11 bajan un grado por compás; c. 13–15 suben; c. 17–19 bajan. Cada ola, 3 compases y
   una cadencia. Técnica: alternar el gesto y su contrario en bloques iguales; la modulación cae en
   la bajada.
3. **La rima binaria.** El cierre de la primera parte (c. 17–20, en do) cierra también la segunda,
   una quinta abajo (c. 49–52). Técnica: en una binaria, guardar el bloque cadencial de la primera
   parte y devolverlo en la tónica como final.

Un cuarto: **el intercambio de ritmos entre el violín y el bajo** (c. 25–32), para renovar la
superficie sin figura nueva.

## 10. Por qué es redonda

Dos ritmos, una célula de tres notas y su contrario, las escalas que bajan. La primera parte es
una ola de cuatro bloques que va a la dominante. La segunda toca la tónica de paso (c. 23), viaja a
re menor, recorre el ciclo de quintas, espera sobre la dominante y respira una vez (c. 36). Tras la
cesura llega la única cima, re6. Al final, un color oscuro (c. 46) y el cierre de la primera parte
en la tónica. La mano derecha del editor añade una tercera voz que la obra no necesita: sin ella,
la pieza ya está completa.

## 11. Preguntas de discriminación

1. **c. 49–52 sustituidos por una cadencia nueva en fa tras c. 48.** Se pierde la rima binaria: el
   final ya no se reconoce como el final de la primera parte, y la segunda acaba con material que
   no ha sonado. *Eje: forma y final. Probable.*
2. **El violín sigue en tresillos en c. 36, sin el silencio, y entra en c. 37 sin cesura.** La única
   respiración de la obra desaparece y re6 llega sin espera: la cima sería un compás más de la
   secuencia. *Eje: costura y clímax. Probable.*
3. **c. 46 en fa mayor, igual que c. 45 y c. 47.** Tres compases iguales antes de la cadencia; se
   pierde el único color menor de la obra. *Eje: color. Dudoso: se oye más pobre, no como un error.*

## 12. Lo bueno frente a lo correcto

| Compás | Qué hace Händel | Lo correcto pero mediocre | Por qué es mejor |
|---|---|---|---|
| 1–3 | La célula sube un grado por compás sobre el pedal do5 del propio violín | Un tema de 4 compases con su semicadencia en c. 4 | Motor y polifonía implícita a la vez; la frase empuja sin pararse |
| 9–11 | Escalas que bajan, en secuencia, para modular a do | Un tema nuevo para la transición | La modulación usa el gesto contrario a la célula; nada nuevo |
| 13–15 | La célula en do, ahora sobre el pedal sol4 | Un segundo tema en la dominante | En una binaria, la tonalidad nueva recibe la misma idea |
| 21–24 | La cabeza en do y en fa (primera inversión), como eslabones de secuencia | Reexposición en fa al empezar la segunda parte | La segunda parte arranca lejos; la tónica es un paso, no una llegada |
| 25–32 | El violín en puntillos, el bajo en tresillos; ciclo de quintas | El violín sigue en tresillos todo el tiempo | El intercambio de ritmos renueva la superficie con los mismos materiales |
| 36–38 | Silencio de negra y re6 en un arpegio nuevo | La célula repetida una octava más alta | Respiro, figuración nueva y la única cima en el punto más lejano |
| 45–47 | La–la♭–la en el mismo compás repetido | Tres compases iguales | El color menor justo antes de cerrar |
| 49–52 | El cierre de la primera parte, una quinta abajo | Una cadencia final nueva | El final se reconoce porque ya cerró una vez |

## 13. Lo que solo se ve leyendo despacio

- **Las escalas que bajan son la célula al revés.** La célula borda una nota y sube un grado;
  c. 9–11 encadenan grupos de tres corcheas que bajan (la–sol–fa, fa–mi–re, re–do–si), con la
  nota repetida entre grupo y grupo. El mismo tresillo, en la dirección contraria.
- **c. 50 y c. 51 son c. 19 y c. 17 con un solo cambio**: si por si♭. La rima final es casi literal;
  lo que la pone en la tónica es una alteración, no una reescritura (gramática §2).
- **La cabeza de c. 23 es literal y no lo parece.** La melodía es c. 1 nota a nota, pero el bajo
  pone la2 en lugar de fa3: la misma frase, en primera inversión, suena a paso y no a regreso.
- **Los dos extremos del plan**: el fa♯ de c. 37–38 (dominante de sol menor, con la cima) y el la♭
  de c. 46 (fa menor). La segunda parte toca el punto más claro y el más oscuro antes de cerrar.
- **El único silencio del violín (c. 36) cae al 69 %**, y la única cima (c. 38) al 73 %: la cesura
  y el clímax, juntos, donde el manual los pide (`obra-completa.md` §6 y §9), en una giga de 1 min
  35 s.
- **El bajo en el bloque repetido sube una octava** (fa2 en c. 41, fa3 en c. 43). Si es de Händel o
  del editor, no se ve; es el único cambio en una repetición literal, el sitio clásico de un eco que
  la edición no marca.
