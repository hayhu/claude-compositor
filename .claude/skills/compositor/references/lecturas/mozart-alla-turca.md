# Mozart: Sonata K. 331, III. Rondo alla turca

> Fuente: `repertorio/corpus/mozart-alla-turca.ly` (Mutopia, en `fuentes-convertidas/mozart-alla-turca/`) · mapa: `anatomia.py mapa mozart-alla-turca` · leída el 14-12-2026 (dos pasadas)

## 1. Identidad

- **Autor y obra**: W. A. Mozart, Sonata para piano en La mayor K. 331, III. *Alla turca*. Piano solo.
- **Carácter**: marcha «a la turca», rápida y brillante. Periodos cuadrados, percusión imitada,
  siempre picado.
- **Tempo y compás**: Allegretto, ♩ = 126 (lo pone el corpus; la fuente no da metrónomo), 2/4.
- **Duración**: 216 compases tal como suenan (el corpus despliega las repeticiones), unos 3 min 25 s.
- **Tonalidad**: la menor y La mayor, con un episodio en fa♯ menor. Acaba en La mayor.
- **Lo que no se ve**:
  - no hay pedal escrito;
  - las dinámicas son del editor de Mutopia, no se distinguen las de Mozart y faltan desde c. 129;
  - el c. 1 une la anacrusa y el primer compás;
  - la repetición de B′ (c. 177–184) lleva casillas escritas a mano que el corpus no despliega:
    se oye una vez, con las dos casillas seguidas (c. 184, de un tiempo, y c. 185);
  - el «tambor» de la izquierda lleva una apoyatura arpegiada desde abajo que solo está en el `.ly`;
  - **c. 28 (y sus repeticiones, 44, 156, 172)**: el do6 está escrito `c'4*1/2 s8`, una negra impresa que dura una corchea.
    Es un truco de grabado para la ligadura, no una decisión de Mozart; el texto y el MIDI del corpus
    la tocan corta. En la partitura es una negra acentuada, como la de c. 4.

## 2. Mapa

| Sección | Compases | Función | Tonalidad | Qué es |
|---|---|---|---|---|
| A | 1–48 | inicio, apretado (1) | la m (b en Do) | Binaria redondeada: a (1–8) dos veces; b (17–24) + a′ (25–32), dos veces |
| B | 49–64 | estribillo, apretado (1) | La | Marcha en octavas sobre el «tambor»: 4 + 4, dos veces |
| C | 65–80 | medio, apretado (2) | fa♯ m → do♯ m | Semicorcheas continuas: 8 compases, dos veces |
| D + C′ | 81–112 | medio, algo suelto (2) | La → fa♯ m | Escalas en La (81–88) y C′ (89–96), que cierra en fa♯ m; el par, dos veces |
| B | 113–128 | regreso (1) | La | Literal, dos veces; *ff* en c. 127 |
| A | 129–176 | regreso (1) | la m | Literal entero, con sus repeticiones |
| B′ | 177–184 | final (2) | La | B en octavas quebradas, en semicorcheas |
| Coda | 185–216 | final (3) | La | Dos periodos de 6 + 6, cada uno tras el mismo compás de enlace, y un remate de 6 |

El modo se alterna en cada sección: menor (A), mayor (B), menor (C), mayor y menor (D, C′), mayor
(B), menor (A), mayor (B′ y coda). La tónica es siempre la, salvo fa♯ menor, el relativo de La; la
menor ocupa 96 compases (44 %), La mayor 88 (41 %) y fa♯ menor 32 (15 %). No hay ni un compás de
transición. El mapa marca 150 de 216 compases como literales (69 %): Mozart escribe unos 80
compases distintos. **Por qué así**: con secciones tan cerradas, el contraste tiene que estar en
la costura misma. Cada frontera cambia el modo, y eso basta para que una sucesión de periodos
cuadrados suene a viaje y no a lista.

## 3. El tema

- **Frase de 8 que no cierra en casa.** Los c. 1–4 son un solo acorde de la menor; los c. 5–8 se
  van a mi menor y cadencian ahí (bajo mi, c. 8). Si a cerrara en la, su repetición (9–16) sonaría
  a dos finales seguidos. Abierta, pide la vuelta; el cierre en la se guarda para a′ (c. 32), tras b.
- **Célula**: cuatro semicorcheas que rodean una nota empezando por la de arriba (si4–la4–sol♯4–la4)
  y una corchea picada. El giro se dice sobre la, do y mi (anacrusa, c. 1, c. 2): por debajo, la
  melodía es el arpegio la–do–mi. Se recuerda porque la figura es fija y lo único que cambia es la
  nota que rodea.
- **Cima**: do6 en c. 4, a mitad de frase. La prepara c. 3: el giro una octava más arriba, dos
  veces seguidas, sin corchea entre medias, el único compás de semicorcheas continuas del tema. El
  bajo lo subraya doblando sus ataques (la3 dos veces por compás en lugar de una). Ámbito: sol♯4–do6.
- **Dos iguales y el tercero desviado**: c. 5 y c. 6 son idénticos (si5 con una apoyatura doble
  sol–la y terceras que bajan); c. 7 cambia la última tercera a re♯–fa♯ para cadenciar. **Por qué**:
  tras la cima, la frase se queda quieta en un gesto percusivo sobre un bajo fijo. La repetición
  convierte el gesto en sello; en secuencia sería melodía y perdería lo «turco».
- **Bajo y ritmo armónico**: la (1–4), mi (5–7), si–mi (7–8). Un acorde cada cuatro compases, y el
  único cambio rápido, en el último medio compás (c. 7), es lo que suena a cadencia. Es una regla de
  toda la obra: el ritmo armónico solo se acelera en las cadencias (dos acordes por compás en
  c. 29–31; cuatro, I–vi–IV–V, en c. 87). La armonía lenta deja oír la velocidad de la superficie, y
  la aceleración marca la llegada sin cambiar la figura.
- **El estribillo B sale del tema**: c. 49 tiene el ritmo de c. 4 (negra y dos corcheas) y empieza
  en do♯6, la cima de a alterada; el cambio de modo cabe en una nota. La bajada de c. 50
  (do♯6–si5–la5–sol♯5) es la de c. 7 un grado más arriba.
- **Dos células para toda la obra**: el giro (C, las anacrusas, la coda) y la negra con dos
  corcheas picadas (B, el remate).

## 4. Qué vuelve y cómo

| Regreso | Compases | Clase | Qué cambia y por qué |
|---|---|---|---|
| a | 9–16 | literal | Nada; el último medio compás es la anacrusa de b. La repetición es lo que obliga a no cerrar a en la |
| a′ | 25–32 | variado, la cadencia | 25–27 = 1–3; desde la cima (c. 28) cadencia nueva en la menor: la misma cabeza, otra llegada |
| B | 57–64 | literal | Solo la dinámica (en esta edición, *f* en vez de *p*) |
| C′ | 89–96 | variado, la cadencia | 89–91 = 65–67; desde el 4.º compás (c. 92), cadencia nueva en fa♯ por el iv. La misma regla que a′ |
| B | 113–128 | literal | Nada; *ff* en c. 127, a las puertas de A |
| A | 129–176 | literal | 48 compases idénticos a 1–48 |
| B′ | 177–184 | variado, la superficie | Las mismas notas, cada octava partida en dos semicorcheas; el primer tiempo, cortado por un silencio |
| Coda | 185–216 | derivado | El do♯6 de B, tenido; el giro; el «tambor» en las dos manos |

La regla es fija: lo que vuelve, vuelve igual, y solo cambia la cadencia (a′, C′) o, al final, la
superficie (B′). **Por qué funciona**: con frases tan cuadradas, el oyente predice cada vuelta.
Mozart no le sorprende con el material, sino con la cadencia, lo único que cambia de una vuelta a
otra. La variación de superficie se reserva para B′, justo antes de la coda: es la única vez que la
superficie se acelera, y así la coda arranca ya con energía.

## 5. Costuras

Todas siguen un molde: la cadencia cae en el primer tiempo, la izquierda calla en el segundo y la
derecha toca ahí la anacrusa de lo que viene. **El silencio del bajo es lo que hace funcionar la
costura**: si la izquierda mantuviera el acorde de cadencia, la anacrusa quedaría armonizada con la
sección vieja. Sin bajo, no pertenece a ninguna, y se puede cambiar de modo o de tonalidad sin
transición.

- **c. 8, 24, 128**: la anacrusa del tema (si4–la4–sol♯4–la4).
- **c. 16, 32**: terceras do–mi, re–fa, la textura de b.
- **c. 48 → 49 y 112 → 113 (a B)**: octavas la–si, sin tercera; el do♯ llega en el tiempo fuerte de
  c. 49, en la nota más alta.
- **c. 64 → 65 (La → fa♯ m)**: anacrusa en giro (do♯6–re6–do♯6–si5), que cae en la5 sobre fa♯. El la
  es común a los dos acordes.
- **c. 80 → 81 y 96 → 97 (a D)**: anacrusa que baja por grados (mi–re–do♯–si) hasta la4, donde
  empieza la escala.
- **c. 128 → 129 (La → la m)**: el giro, que no tiene ni do ni do♯; el do natural llega en el
  tiempo fuerte.
- **c. 176 → 177**: la anacrusa ya viene en octavas quebradas (la4–la5–si4–si5) y anuncia la variante.
- **c. 184 → 185**: segunda casilla, la octava de la con *tenuto* y do♯6 con puntillo: la coda.

Cada anacrusa es, además, un trozo de la sección que anuncia (§13). Por eso ninguna costura suena a
remiendo.

## 6. Tensión y cima

- **Sin clímax de desarrollo**: la tensión sube por escalones, sección a sección. Los ejes son el
  registro y la densidad, porque la armonía de cada frase es casi solo tónica y dominante.
- **El techo sube por secciones**: do6 en A (c. 4); do♯6 en B (c. 49); re6 en C (c. 68; insistente
  en 93–94); mi6 solo en la coda (c. 191, al 88 %; 204, 212, 214). Con secciones igual de apretadas
  y en el mismo tempo, el registro es lo que dice que la obra avanza.
- **El mi6 cae siempre en la última corchea del compás** (191, 204, 212, 214), nunca en el tiempo
  fuerte. La nota más alta hace de resorte hacia la tónica, no de meta: el tiempo fuerte sigue siendo
  del la.
- **Densidad máxima en la coda**: acordes arpegiados en la derecha (186 y siguientes) y, en c. 198–204
  (91–94 %), la única vez que la izquierda va en semicorcheas.
- **El color, en las cadencias de cierre**: la sexta aumentada alemana sobre fa en c. 28 (fa–la–re♯
  en la izquierda, con el do6 de la melodía como cuarta nota), dos acordes por compás en 29–31 (i6/4,
  vii°4/3, i6, ii°6, i6/4–V con trino), y en C′ una voz interior cromática sobre la pedal do♯
  (sol♯3–sol3–fa♯3, c. 92) hacia el iv. El cuerpo de cada frase es diatónico; por eso el color se oye
  como llegada.
- **Dinámica (de esta edición)**: casi todo *p* y *f*, con un solo *ff* (c. 127, al 58 %), a las
  puertas del regreso de A.

## 7. Final

- **Coda (c. 185–216, 15 %)**: un compás de enlace (185), dos frases de 6 (186–191, 192–197), el
  mismo enlace (198), otras dos de 6 (199–204, 205–210) y un remate de 6 (211–216). Cada frase es
  2 + 2 + 2: el do♯6 tenido sobre un acorde arpegiado (dos veces); el giro y el IV; el I y el V. Tras
  doscientos compases de frases de 8, la de 6 llega dos compases antes de lo esperado: el oído la
  toma como función final sin que cambie el material.
- **Antecedente y consecuente, con una sola capa cambiada**: las frases impares (186–191, 199–204)
  acaban en un V tenido con el salto a mi6 en la última corchea, que se encadena con la frase
  siguiente sin parar. Las pares (192–197, 205–210) acaban en el V en corcheas repetidas y cierran
  en el I (198, 211). Es un periodo de 12 dicho dos veces: la coda puntúa sin detenerse.
- **La tercera frase cambia una sola capa**: en 199–204 la derecha repite su melodía en notas sueltas
  y la izquierda pasa a semicorcheas; el IV de c. 202 suena sobre la pedal la (como 6/4), no sobre re.
  Es el punto más denso y el más quieto en el bajo a la vez: el movimiento sube a la superficie
  mientras la tónica se clava.
- **Remate**: arpegio de la tónica en octavas que saltan: la–do♯, la–mi, la–do♯ (c. 211–213, negra
  con puntillo y corchea) y los tres en un compás de corcheas (c. 214). Luego, dos acordes de la
  (c. 215–216).
- **Rimas**: el do♯6 tenido es la primera nota de B (c. 49); el giro de c. 188 (re6–do♯6–si5–do♯6)
  es la célula de c. 1; el «tambor» pasa a las dos manos. Lo único nuevo es el mi6.

## 8. La mano izquierda

- **Bajo y acorde repetido** (a, C, D; unos 110 compases con repeticiones): una nota grave y tres
  corcheas con el acorde. Se para en el primer tiempo de cada cadencia y calla en el segundo (§5).
- **Octavas quebradas** (b, c. 17–24): do3–do4–mi3–mi4 y sol3 en negra. Es la única vez que el bajo
  traza una línea (do–mi–sol, la–do–mi). Le toca en b porque b es una secuencia: la línea del bajo
  es lo que se transporta y se reconoce.
- **El «tambor»** (B, B′ y la coda; unos 65 compases): la3 en corcheas, con una apoyatura arpegiada
  desde abajo (la2–do♯3–mi3) en el primer tiempo. Su único movimiento, re–re♯–mi en c. 51, separa el
  antecedente del consecuente (§13).
- **El bajo de C dibuja el giro** (c. 65–69): fa♯–sol♯–fa♯–mi♯–fa♯, una nota por compás, con la
  dominante en inversiones (V4/3, V6) para que el bajo vaya por grados.
- **Semicorcheas** (c. 198–204): el acorde desplegado (la3–mi4–do♯4–mi4) cuando la derecha tiene
  notas tenidas.
- **Socio**: ninguno. La izquierda nunca toma la melodía ni imita: es armonía y percusión. La segunda
  voz va en la derecha (terceras en b, octavas en B). **Por qué**: en una marcha, el bajo que no
  canta es el que marca el paso; la línea solo aparece donde hay que transportar algo (b, C).

## 9. Tres trucos de oficio

1. **La costura de medio compás, con la anacrusa sin tercera.** La cadencia, en el primer tiempo; el
   bajo calla; en el segundo, la anacrusa de lo que viene, que es un trozo de ello (c. 8, 48, 64,
   80, 128). En los cambios de modo, la anacrusa no lleva la tercera (c. 48, 128), y el modo nuevo
   cae en el tiempo fuerte. Técnica: coser sin transición; la frontera es el silencio del bajo.
2. **El techo, un escalón por sección.** do6 (A), do♯6 (B), re6 (C) y mi6 solo en la coda (c. 191),
   en la parte débil del compás. Técnica: planear la nota más alta de cada sección como una escalera
   y guardar el último peldaño para el final.
3. **El regreso que conserva tres compases y cambia la cadencia desde el cuarto.** a′ (c. 28) y C′
   (c. 92) repiten la cabeza y se desvían justo donde estaba la cima, hacia un acorde de
   predominante (sexta aumentada; iv). Técnica: el oyente reconoce el regreso por la cabeza y siente
   la llegada por el color de la cadencia; la cima es el punto de bisagra.

Un cuarto: **la coda de frases de 6 en pares**, antecedente encadenado y consecuente cerrado,
distinguidos por una sola capa (dónde caen las corcheas repetidas, §13).

## 10. Por qué es redonda

Todo es igual de apretado: periodos de 8, regresos literales y ninguna transición. Debería sonar a
una sucesión de canciones, y no lo hace. Las secciones comparten la tónica la y dos células; las
costuras son siempre una anacrusa sobre el silencio del bajo, de modo que nada se para; el modo
cambia en cada frontera; y el registro sube un peldaño en cada sección. Lo único que cambia en los
regresos es la cadencia, que es justo lo que el oyente no puede predecir. La coda es lo único
suelto: rompe la frase de 8 y toca por fin el mi6.

## 11. Preguntas de discriminación

1. **El mi6 de la coda (c. 191, 204) cambiado por re6.** Re6 ya sonó en C y C′. La escalera
   do6 → do♯6 → re6 → mi6 se quedaría en el tercer peldaño, y la coda sonaría a otro episodio. En una
   obra sin clímax armónico, la nota nueva es casi lo único que dice «final». *Eje: registro.
   Probable.*
2. **En c. 28, el bajo la bajo el do6, como en c. 4, y la cadencia empezando en c. 29.** Es lo que
   haría un compositor correcto: cuatro compases literales y luego la fórmula. Se pierde la bisagra:
   hoy, la misma cima suena sobre fa (sexta alemana) y el oyente nota el desvío en el punto más alto.
   Con tónica, a′ sonaría a a con una coletilla, y la llegada de c. 32 no pesaría más que la de c. 8.
   *Eje: llegadas y color. Probable.*
3. **c. 197 acaba como c. 191: V tenido y salto a mi6.** Las cuatro frases de la coda acabarían
   igual, todas encadenadas; desaparece la diferencia entre antecedente y consecuente, el mi6 suena
   cuatro veces en vez de dos antes del remate y la coda pierde su puntuación (la parada en el I de
   c. 198). Sonaría a una cadena de frases sin respiración. *Eje: repetición y llegadas. Probable: se
   oye como menos clara, no como un error.*

## 12. Lo bueno frente a lo correcto

| Compás | Qué hace Mozart | Lo correcto pero mediocre | Por qué es mejor |
|---|---|---|---|
| 5–8 | La frase va a mi menor y cadencia allí | Cadenciar en la menor en c. 8 | Abierta, la repetición (9–16) no suena a dos finales; el cierre en la se guarda para a′ y pesa más |
| 17–24 | b es un módulo de 2 compases dicho dos veces en Do y dos en la menor; las terceras de la anacrusa bajan una tercera (do–mi, re–fa → la–do, si–re) y ya están en la tonalidad nueva | b cadencia en Do y añade un puente de vuelta | La secuencia misma devuelve a casa y acaba en V de la: cero compases de transición |
| 28 | La cima (do6) sobre fa–la–re♯, la sexta alemana; la–si en lugar de la–do empuja a repetir el do6 en c. 29, desde donde baja una octava entera hasta la4 | Repetir c. 4–7 y cadenciar en c. 8 | El desvío cae en el punto más alto; la cabeza conocida y la llegada nueva se oyen a la vez, y la bajada es la primera vez que la melodía recorre todo su ámbito |
| 48, 128 | Anacrusas sin tercera en los cambios de modo | Un puente que modula, o una anacrusa con do♯ | El modo cambia de golpe en el tiempo fuerte, sin falsa relación ni transición |
| 65–69 | El bajo hace fa♯–sol♯–fa♯–mi♯–fa♯ (V en inversiones) | Bajo fa♯–do♯–fa♯ en estado fundamental | El bajo va por grados y es el giro de c. 65 aumentado: la célula llega al bajo sin que se note |
| 92–93 | C′ se desvía en su cuarto compás: la oscilación do♯6–si♯5 se queda y sube un semitono, re6–do♯6, sobre el iv | Repetir C entero y cadenciar en do♯ menor, como en c. 72 | El episodio cierra en su propia tónica (fa♯) y la tensión sube un semitono en el mismo gesto, sin material nuevo |
| 186–210 | Frases de 6 (2 + 2 + 2) en pares: la primera encadenada por el mi6, la segunda cerrada en el I | Otro periodo de 8 con cadencia perfecta, o cuatro frases iguales | La frase corta suena a coda sin material nuevo; el par puntúa sin detener la marcha |
| 191, 204 | La nota más alta (mi6), en la última corchea, como anacrusa | Un mi6 largo en el tiempo fuerte, como cima | La cima no frena: salta hacia la tónica y el tiempo fuerte sigue siendo del la |

## 13. Lo que solo se ve leyendo despacio

- **Cada anacrusa es el final de un compás de la sección que anuncia**:
  - la de B (la–si, c. 48) es la segunda mitad de c. 49;
  - la de C (do♯6–re6–do♯6–si5, c. 64) es la segunda mitad de c. 68, el cuarto compás de C;
  - la de D (mi–re–do♯–si, c. 80) es la segunda mitad de c. 82;
  - la de A (si–la–sol♯–la) es el giro de c. 3, una octava más abajo.
  La costura no se nota porque el oyente ya está oyendo la sección nueva antes de que empiece.
- **El bajo de C es su melodía, aumentada ocho veces.** Las cuatro primeras semicorcheas de c. 65
  (la5–si5–la5–sol♯5: tono arriba, tono abajo, semitono abajo) son, con los mismos intervalos, el
  bajo de c. 65–68 (fa♯3–sol♯3–fa♯3–mi♯3), una nota por compás. Es el giro del tema rotado (empieza
  en la nota principal) y llevado del adorno al bajo.
- **La cadencia de a′ contiene el giro a media velocidad.** En c. 29–30, la bajada desde la cima pasa
  por si5–la5–sol♯5–la5 en corcheas, la misma figura y el mismo registro que c. 3. La cadencia nueva
  no trae material: es la célula, más lenta, sobre la armonía que se acelera.
- **Antecedente y consecuente de B se distinguen en el bajo** (c. 51 frente a 55): re–re–re♯–re♯
  empuja al V (semicadencia); re–re–mi–mi va derecho a la tónica. La melodía cambia también, pero la
  dirección la da el re♯.
- **En la coda, las corcheas repetidas cambian de sitio.** En el antecedente, el I va en corcheas
  repetidas con apoyatura de re6 (c. 190) y el V es largo (c. 191); en el consecuente, el I es largo
  (c. 196) y el V va en corcheas con apoyatura de do♯6 (c. 197). Esa permuta es lo único que
  convierte una frase abierta en una cerrada. Las apoyaturas son, además, las dos primeras notas del
  giro.
- **El remate comprime su propio arpegio**: c. 214 (la–do♯–la–mi en corcheas) es c. 211–212 en la
  mitad de tiempo. La aceleración de la última figura sustituye al *ritardando* que no está escrito.
- **A′ y C′ se desvían en el mismo compás de la frase**, el cuarto (c. 28, c. 92), y los dos hacia un
  predominante. Es el mismo molde en dos tonalidades.
