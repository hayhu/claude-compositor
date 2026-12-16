# Bach: Suite para violonchelo n.º 1 BWV 1007, Sarabande

> Fuente: `repertorio/corpus/bach-bwv1007-4.ly` · corpus: `bach-bwv1007-4` · leída el 14-12-2026

## 1. Identidad

- **Autor y obra**: Johann Sebastian Bach, Suite n.º 1 en sol mayor BWV 1007 (hacia 1720), 4.º
  movimiento, *Sarabande*. Violonchelo solo. Fuente de Mutopia (Andreas Scherer); el corpus la da
  como Schirmer, 1916. El archivo es una versión para viola transportada una octava abajo
  (`\transpose c c,`).
- **Carácter**: zarabanda lenta, grave y ornamentada. Sin dinámicas ni tempo escritos. El corpus
  toma ♩ ≈ 54.
- **Compás**: 3/4. Forma binaria: 8 + 8 compases, cada mitad con signo de repetición.
- **Compases**: 16. **Las repeticiones no están desplegadas** (el `corpus.toml` dice que sí): las
  barras `:|.|:` y `:|.` de la fuente son tipos de barra, no `\repeat`. Tocada: 32 compases.
- **Duración**: unos 53 s sin repeticiones; 1 min 47 s con ellas.
- **Tonalidad**: sol mayor. La primera mitad va a re (V); la segunda pasa por mi menor (vi), do
  (IV) y la menor (ii).
- **Adornos**: seis trinos en el `.ly` (c. 2, 4, 5, 6, 10, 11), que el texto no muestra.

## 2. Mapa

| Sección | Compases | Función | Tonalidad | Qué es |
|---|---|---|---|---|
| 1.ª mitad, a | 1–4 | inicio, apretado (1) | Sol | Acordes y notas largas en el 2.º tiempo; se para en fa♯3 con trino (c. 4) |
| 1.ª mitad, b | 5–8 | medio → final (2) | Sol → Re | Secuencia de dos compases (c. 5–6), carrera de semicorcheas (c. 7), cadencia en re (c. 8) |
| 2.ª mitad, c | 9–12 | medio (3) | Re7 → mi m | Abre con el acorde más lleno (re7, c. 9); cadencia en mi menor (c. 12) |
| 2.ª mitad, d | 13–16 | final (2) | Do → la m → Sol | El do2 (c. 13), el mayor ámbito (c. 14), dos voces escritas (c. 15), cadencia (c. 16) |

Cuatro frases de cuatro compases y cuatro llegadas: c. 4 (débil, sobre V), c. 8 (re), c. 12
(mi menor) y c. 16 (sol). **Por qué así**: la binaria barroca no tiene regreso del tema; la
unidad la dan el ritmo de la danza, que no cambia, y una fórmula de cadencia que se repite en
tres tonalidades (§4). Las repeticiones hacen que cada mitad suene dos veces: la repetición
literal está en el nivel de la mitad, no de la frase.

## 3. El tema

- **Frase**: 4 compases (c. 1–4). No hay un tema que vuelva; lo que define la pieza es el gesto
  del primer compás: un acorde en el tiempo 1 y la nota más larga en el 2.
- **c. 1**: sol2–re3–si3 en negra; en el tiempo 2 entran a la vez do4 (negra con puntillo) y
  sol2–mi3 en blanca. El acorde nuevo (do sobre sol, IV en segunda inversión) y la nota larga caen
  en el 2.º tiempo. **Por qué**: así se oye el acento de zarabanda desde el primer compás, sin
  escribir ningún acento.
- **La voz de arriba**: si3–do4–si3 (c. 1) y do4–si3 (c. 2, con trino): una bordadura de semitono
  que el oído reconoce aunque esté repartida entre acordes y adornos.
- **Cima**: re4 en c. 3, atacado en corchea y abandonado por un salto de sexta hacia abajo, a fa3.
  Re4 es la nota más aguda de la obra y suena tres veces (c. 3, 7, 14), cada vez con otra función
  (§13).
- **Ámbito**: do2–re4, 26 semitonos. Es un instrumento solo: el ámbito es el de bajo y melodía
  juntos.
- **Bajo**: sol2 tenido dos compases (c. 1–2), do3 (c. 3), re7 sobre fa♯3 (c. 4), si2 (c. 5), do♯3
  (c. 6), la2–re3 (c. 8). El bajo de la primera frase es un pedal de tónica con la subdominante
  encima: la frase no se mueve hasta c. 3.

## 4. Qué vuelve y cómo

No hay regresos compuestos: nada vuelve entero. Lo que vuelve son rimas.

| Rima | Compases | Qué es | Por qué |
|---|---|---|---|
| La fórmula de cadencia | 8, 12, 16 | Giro de semicorcheas, la tónica en negra en el tiempo 2 y su octava grave en el 3 (re3–re2, mi3–mi2, sol3–sol2) | Las tres llegadas suenan como la misma, en tres tonalidades: es la rima de la danza |
| El arranque de cada mitad | 1 → 9 | La voz de arriba con do4 en puntillo en el 2.º tiempo y bajada a si3, primero sobre do/sol, luego sobre re7 | La segunda mitad empieza como la primera, pero sobre la dominante que la devuelve a casa |
| c. 2 → c. 11 | | Fa♯3–la3–si3–do4 y resolución en el 2.º tiempo; en c. 11, re♯3 por fa♯3 | Una nota cambiada convierte la vuelta a sol en el camino a mi menor (gramática §2) |
| c. 3 → c. 13 | | V7 de IV con fa♮ que resuelve a mi en el 2.º tiempo | La única subdominante de cada mitad, la segunda con el do2 |
| El ritmo de c. 5 | 10, 14 | Arpegio de semicorcheas en el tiempo 1 y nota con puntillo en el 2 | La secuencia de c. 5–6 da el molde de los compases de tensión |
| Las mitades | 1–8, 9–16 | Signo de repetición | La repetición literal que la binaria sí tiene |

El mapa marca casi todo como `N`; las relaciones son de ritmo y de función, no de alturas.
**Por qué basta**: en 16 compases, una danza no necesita un tema que vuelva; necesita que cada
compás sea reconocible como la misma danza (el 2.º tiempo) y que las llegadas rimen.

## 5. Costuras

- **c. 4 → 5**: la primera frase no cierra. El fa♯3 con trino (c. 4, tiempo 2) es la tercera de
  re7, y la línea sigue (mi3–re3) hacia el la3 de c. 5. La semicadencia se dice y se cruza.
- **c. 8 → 9 (entre las mitades)**: la primera mitad cierra en re2. La segunda abre sobre re2–la2 y
  añade do4 en el tiempo 2: la tónica de re se vuelve dominante de sol con una nota. **Por qué**:
  la binaria necesita volver; la vuelta empieza en el primer acorde de la segunda mitad, sin puente.
- **c. 12 → 13**: la cadencia en mi menor (mi2) se abandona en seguida: si2–re3 con fa3 (sol7 sobre
  si) y, en el tiempo 2, do2–sol2–mi3. El mi3 de la cadencia reaparece en el mismo sitio, ahora como
  tercera de do. La tonalidad recién ganada dura un compás: la obra no se queda en el relativo.
- **c. 15 → 16**: dos voces escritas (re3 ligado arriba y si2–do3–la2–si2 debajo), luego una escala
  que sube re3–mi3–fa♯3–sol3–la3–do4–si3–sol3 y la fórmula de cadencia. La última frase llega por
  arriba y cae a sol2.

## 6. Tensión y cima

- **Sin dinámicas**: la tensión se hace con el registro y la densidad.
- **El acorde más lleno** es re2–la2–fa♯3–do4 (c. 9, tiempo 2): cuatro notas, la séptima arriba,
  al empezar la segunda mitad.
- **El suelo se guarda**: do2, la cuerda más grave del violonchelo, suena una sola vez, en c. 13
  (tiempo 2, hacia el 77 %), bajo la subdominante. Hasta entonces el bajo no pasa de re2.
- **El mayor ámbito en un tiempo**: c. 14, sol♯2 contra re4 (tritono más octava), que resuelven en
  movimiento contrario a la2 y do4 (la menor, tiempo 2). Es el punto de más tensión de la obra, al
  81–88 %.
- **Por qué ahí**: la última frase concentra el do2, el ámbito máximo, la tercera aparición de re4
  y la única escritura a dos voces reales (c. 15). La subida es de registro abierto (grave y agudo
  a la vez), no de altura: re4 ya había sonado en c. 3.

## 7. Final

- **La cadencia (c. 16)** es la de c. 8 y c. 12: re3–sol3–la3–fa♯3, sol3 en el tiempo 2, sol2 en el
  3. No hay *ritardando* ni calderón escritos.
- **Por qué no hace falta más**: la fórmula ya ha sonado dos veces en otras tonalidades; la tercera,
  en la tónica, es la que resuelve la rima. Y el sol2 del final es el mismo del primer acorde: la
  pieza acaba en el suelo donde empezó.
- **Lo que tiene la última frase y no las otras**: dos voces escritas (c. 15) y ningún trino. Los
  seis trinos están en c. 2–11; en c. 13–15 el 2.º tiempo se marca con el registro y una ligadura,
  no con adornos.

## 8. El acompañamiento: la polifonía implícita

- **Acordes en los pilares**: tres notas en c. 1 y c. 2, dos o cuatro en c. 9, en c. 10 y en
  c. 13–14. Ponen el bajo y la armonía donde la danza pesa.
- **El bajo por registro**: en los compases de semicorcheas, la nota grave del tiempo 1 hace de
  bajo y el resto es la voz de arriba. En c. 5, la3–fa♯3–re3–do3 (re7 que baja) y si2 en el
  tiempo 2: el do3, última nota del arpegio, es la séptima, y resuelve por grado en el si2 con trino.
  En c. 6, lo mismo un grado arriba: si3–sol3–mi3–re3 → do♯3.
- **Dos voces que resuelven a la vez**: c. 14, sol♯2 abajo y re4 arriba en la misma negra; el
  sol♯ sube a la, el re baja a do. Una sola línea hace la resolución de un acorde de séptima entero.
- **La disonancia por salto**: c. 3, re4 → fa3 (la séptima de sol7, una sexta más abajo) y mi3 en
  el tiempo 2. El salto parte la línea en dos voces y la de abajo resuelve.
- **Dos voces escritas** solo en c. 15 (re3 ligado sobre si2–do3–la2–si2). Es la gramática §11 en un
  violonchelo: la nota se mantiene arriba y la armonía cambia debajo.

**Por qué importa**: cada técnica coloca la tensión en el tiempo 1 y la resolución en el 2. La
polifonía implícita no es un adorno de textura: es lo que hace sonar el acento de la zarabanda.

## 9. Tres trucos de oficio

1. **El acento del 2.º tiempo, por seis medios distintos.** La nota más larga (c. 1, 3, 5, 6),
   el acorde (c. 2, 9, 14), el trino (los seis, todos en el tiempo 2), la resolución de una séptima
   (c. 5, 6, 14), el bajo más grave (c. 13) y una ligadura (c. 15). Técnica: en una danza ternaria
   lenta, cambiar el medio y mantener el sitio; nunca dos compases seguidos con el mismo recurso.
2. **La séptima al final del arpegio, la resolución en la nota larga.** El tiempo 1 baja por un
   acorde de séptima y acaba en la séptima (do3 en c. 5, re3 en c. 6); el tiempo 2 la resuelve con
   puntillo y trino. Técnica: unir la disonancia y el acento en un solo gesto.
3. **Una fórmula de cadencia para todas las llegadas.** Giro de cuatro semicorcheas, la tónica en
   el tiempo 2 y su octava grave en el 3 (c. 8, 12, 16). Técnica: en una pieza breve sin tema que
   vuelva, la rima de las cadencias da la unidad.

Un cuarto: **guardar la cuerda grave para la subdominante de la última frase** (c. 13).

## 10. Por qué es redonda

Dieciséis compases, cuatro frases de cuatro y una sola idea rítmica: el peso en el segundo tiempo.
La armonía sale a re y vuelve por mi menor, do y la menor, el camino más corto por los grados
vecinos. Las tres cadencias principales son la misma fórmula, y la última está en la tónica. Lo
grave, lo abierto y lo polifónico se guardan para la última frase, que es la que más pesa sin subir
de altura. No sobra nada: cada compás tiene un acento en el 2.º tiempo hecho con un medio distinto.

## 11. Preguntas de discriminación

1. **c. 13 con el acorde de do en do3–sol3–mi3, sin el do2.** La subdominante de la segunda mitad
   sería un acorde más; se pierde la única vez que suena la cuerda grave, y el registro de la obra
   no se abre al final. *Eje: color y registro. Probable.*
2. **Los trinos y las notas largas en el tiempo 1 (c. 5–6: la nota con puntillo primero y el
   arpegio después).** La pieza seguiría en 3/4, pero ya no sería una zarabanda: el acento se iría
   al tiempo fuerte y la séptima no resolvería en el acento. *Eje: textura y carácter. Seguro.*
3. **La segunda mitad empieza en sol con c. 1 literal, en lugar de re7 (c. 9).** Sería un regreso
   al tercer cuarto de una pieza de 16 compases; la binaria pierde su movimiento de vuelta, y el do4
   del 2.º tiempo deja de ser una séptima que tira hacia sol. *Eje: forma y llegadas. Probable.*

## 12. Lo bueno frente a lo correcto

| Compás | Qué hace Bach | Lo correcto pero mediocre | Por qué es mejor |
|---|---|---|---|
| 1 | Acorde en el tiempo 1; la nota más larga y un acorde nuevo en el 2 | Acorde en el 1 y una línea por grados | El acento de la danza se oye sin escribirlo |
| 3 | La cima re4 cae una sexta a fa3, la séptima, que resuelve a mi3 en el tiempo 2 | Llegar a re4 por grados y quedarse | La cima abre dos voces y la resolución cae en el acento |
| 5–6 | Secuencia: la séptima cierra el arpegio y resuelve en la nota con trino | Arpegio y trino en el tiempo 1 | Disonancia y acento en un solo gesto |
| 7 | Semicorcheas seguidas, sin nota larga; re4 en el tiempo 2 | Otro compás con trino en el 2 | El empuje hacia la cadencia hace que la parada de c. 8 se note |
| 9 | La segunda mitad abre con re7 a cuatro notas y la voz de arriba de c. 1 | Empezar en re con un material nuevo | Rima con el comienzo y ya va de vuelta a sol |
| 11 | c. 2 con re♯ en lugar de fa♯ | Un compás nuevo para ir a mi menor | Una nota cambia el destino de una figura conocida |
| 13 | Do2, la cuerda más grave, en el 2.º tiempo y bajo la subdominante | Do3, como un acorde más | El suelo guardado marca la última frase |
| 15 | Dos voces escritas: re3 ligado sobre un giro del bajo | Otro arpegio de semicorcheas | La polifonía implícita se hace real antes del final |

## 13. Lo que solo se ve leyendo despacio

- **Re4, tres veces y tres funciones.** En c. 3 es la quinta de sol7, que se abandona en salto; en
  c. 7, la tónica de re en la carrera hacia la cadencia; en c. 14, la séptima de mi7, que resuelve a
  do4. La cima no cambia; cambia lo que significa.
- **Los únicos fa♮ están en c. 3 y c. 13.** Las dos subdominantes de la obra, una por mitad, se
  hacen con la misma séptima (fa → mi en el 2.º tiempo). La segunda lleva además el do2.
- **El suelo de las cadencias sube**: re2 (c. 8), mi2 (c. 12), sol2 (c. 16), mientras el suelo
  absoluto, do2, queda en medio, en c. 13. La última llegada no es la más grave; es la que vuelve
  a la nota del primer acorde.
- **Las semicadencias se cruzan, las cadencias se paran.** Fa♯3 en c. 4 sigue con mi3–re3 en
  corcheas; re3 en c. 8 se queda en negra y salta a re2. La diferencia entre la llegada débil y la
  fuerte es de ritmo, igual que en la Gavota BWV 1006.
- **El 2.º tiempo de c. 15 es una ligadura**: el único compás donde el acento se hace con una nota
  que no se ataca. La última frase lleva la idea de la zarabanda al límite: el peso sin golpe.
