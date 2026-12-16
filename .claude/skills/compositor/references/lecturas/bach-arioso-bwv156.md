# Bach: Arioso (Sinfonía de la cantata BWV 156), arr. Franko

> Fuente: `repertorio/arioso-bach-franko.ly` (y `repertorio/fuentes/arioso/arioso.ly`, con las repeticiones) · corpus: `arioso-bach` · leída el 14-12-2026 (2.ª pasada)

## 1. Identidad

- **Autor y obra**: J. S. Bach, Sinfonía de la cantata BWV 156 (la misma música que el Largo del
  concierto BWV 1056), en el arreglo de Sam Franko para violonchelo y piano (Schirmer, 1915).
- **Plantilla**: violonchelo y piano. El piano reduce un acompañamiento de cuerda: bajo en octavas y
  acordes picados (*staccato* en la fuente).
- **Carácter**: cantabile lento, *molto espressivo*, «con suono».
- **Tempo y compás**: Adagio, ♪ = 63 (♩ ≈ 32), 4/4: se siente en ocho corcheas lentas.
- **Duración**: 20 compases, unos 2 min 30 s tal como están escritos.
- **Repeticiones**: la fuente repite las dos partes, con casillas. El `.ly` del corpus las quita y
  toma las segundas casillas. Con repeticiones serían unos 5 min.
- **Tonalidad**: sol mayor.

## 2. Mapa

| Sección | Compases | Función | Tonalidad | Qué es |
|---|---|---|---|---|
| 1.ª parte, frase a | 1–3 (t. 2) | inicio, apretado | Sol | El tema: 2½ c., cierra en la tónica |
| 1.ª parte, frase b | 3 (t. 3)–7 (t. 2) | inicio | Sol → Re | Respuesta una octava arriba, en *p*; secuencia (c. 4–5); cadencia en Re |
| 2.ª parte, frase c | 7 (t. 3)–11 (t. 2) | medio, suelto | → la m | Fa natural; escala hacia la cima (c. 8–9, *f*); melisma (c. 10) |
| 2.ª parte, frase d | 11 (t. 3)–15 (t. 2) | medio | do (IV) → semicadencia | Segunda ola: tresillos que suben contra un bajo que baja (c. 13–14) |
| Regreso | 15 (t. 3)–17 (t. 2) | regreso, en *pp* | Sol | 2½ c. del tema, desplazados medio compás |
| Final | 17 (t. 3)–20 | final | Sol, con IV | Desvío a do, cadencia rota (c. 18–19), cadencia final con calderón |

Es una binaria redondeada: la 1.ª parte va de I a V (6½ c.); la 2.ª (13½ c.) trae color nuevo, dos
olas y el tema. Desde c. 7 todas las frases empiezan en el tiempo 3.

## 3. El tema

- **La célula**: una nota larga (1¼ tiempos) y tres semicorcheas que suben hacia la siguiente
  (c. 1). Funciona porque la nota larga deja oír la armonía del piano, que cambia cada medio compás,
  y la escalerilla da el empuje hacia el cambio siguiente. La melodía respira al ritmo de la armonía.
- **Por qué la frase a dura 2½ compases**: cierra en sol en c. 3 (t. 2), pero no se detiene. El bajo
  de c. 3 repite el tetracordo de c. 1–2 (sol–fa♯–mi–re) al doble de velocidad, y la frase b empieza
  sobre mi, no sobre sol. La cadencia es real en la melodía y está disimulada en el bajo, así que la
  obra no se para tras su primera idea.
- **Por qué la respuesta va una octava arriba y en *p***: es la misma célula (sol4 tenido, c. 3), y
  el cambio de registro y de dinámica la hace oír como respuesta y no como repetición.
- **Por qué la secuencia de c. 4–5 se oye inevitable**: es una melodía compuesta, dos líneas que
  bajan a una sexta (grave: la3–sol3–fa♯3; aguda: fa♯4–mi4–re4, ver §13). Las dos llegan a la vez
  a la tónica de Re en c. 6, y la cadencia de c. 7 confirma lo que las líneas ya anunciaban.
- **Cima**: do5, una sola vez (c. 9, t. 2, 41 %). Ámbito: sol2–do5.

## 4. Qué vuelve y cómo

| Regreso | Compases | Clase | Qué cambia y por qué |
|---|---|---|---|
| Bajo de c. 1–2 | 3 | disminuido | El tetracordo al doble de velocidad: lleva la música a través de la cadencia |
| Bajo de c. 3 | 13 | transportado una cuarta arriba | Do–si–la–sol, mismo ritmo (largo–corto): la segunda ola arranca con el gesto de la respuesta |
| El tema | 15 (t. 3)–17 (t. 2) ← 1–3 | literal, con la textura | Entra en el tiempo 3, en *pp*: la 2.ª parte va en fase de tiempo 3, y el regreso llega en esa fase sin forzar nada |
| La continuación | 17 (t. 3) ← 3 | desviada | Donde c. 3 cadenciaba (si–la–sol), c. 17 sigue por el arpegio de sol7 hasta fa natural: el regreso no cierra |

Solo vuelve la frase a, y justo hasta su cadencia, que es donde se desvía. Si siguiera, la obra
cerraría en c. 17 y el final sería un apéndice.

## 5. Costuras

- **c. 3 (t. 2 → 3)**: silencio de negra en el violonchelo, pero el bajo y las corcheas picadas no se
  paran (ver §3). La costura está en la melodía, no en la textura.
- **c. 7 (t. 2 → 3)**: la 1.ª parte acaba en re y la 2.ª empieza sin puente, con fa4 sobre si en el
  bajo (semidisminuido de si) y, en c. 8, la séptima disminuida de sol♯. No empieza con el tema en
  la dominante: una sola nota nueva (fa natural) dice «otra parte» y el tema queda guardado para el
  regreso.
- **c. 11 (t. 2 → 3)**: cadencia en la menor (la4, 1½ tiempos), medio tiempo de silencio y do4
  tenido, un registro más abajo y en *mp*. La bajada de registro es la que separa las dos olas.
- **c. 15**: la frase d se para en la dominante (re, con retardo de cuarta) y esa dominante resuelve
  en la primera nota del tema (c. 15, t. 3). La semicadencia y el regreso son el mismo enlace V → I.
  El *poco rit.* (c. 14) y el *a tempo pp* lo dejan oír.
- **c. 18 → 19**: la dominante de c. 18 va a mi menor (vi), no a sol: es una cadencia rota, en *f*.

## 6. Tensión y cima

- **Dos olas con la misma técnica**: en las dos, el bajo baja a su fondo mientras el violonchelo
  sube, y la distancia entre los dos es máxima en la cima.
  - Ola 1 (c. 7–10): fa natural, disminuida de sol♯, escala de c. 8 (sol♯3 → si4) con *cresc.*;
    el bajo cae a mi1 (c. 8, t. 4), la nota más grave de la obra. En c. 9, *f*, el bajo está en la1
    y el violonchelo en do5.
  - Ola 2 (c. 13–14): tresillos que suben de fa♯3 a la4; el bajo baja do2–si1–la1–sol1–fa♯1. *f* en
    c. 14 (65 %), una cima menor (la4): la segunda ola no supera a la primera, porque después viene
    el regreso en *pp* y no un clímax.
- **Por qué la escala no llega directa a do5**: sube hasta si4 (c. 8), cae a re4 y baja a la3, que
  resuelve la disminuida en el grave; después salta una décima. Así do5 llega como resolución del
  si4 que se quedó colgado arriba (§13) y además con impulso.
- **El piano se para en la cima**: en c. 9 deja las corcheas picadas y liga los acordes a
  contratiempo. Es el único compás así; el pulso que no se ha detenido en ningún otro sitio se
  detiene para que la cima suene sola.

## 7. Final

- **Desvío a la subdominante (c. 17–18)**: fa natural y sol7 → do. Tras un regreso que podría cerrar,
  la subdominante abre un último espacio.
- **Cadencia rota (c. 18 → 19)**: el violonchelo llega a sol3, pero el bajo pone mi. El *f* cae sobre
  el acorde equivocado, y por eso hace falta un compás más: vi – V de V – I6 – IV – V, con el ritmo
  armónico en corcheas, calderón en la dominante y una apoyatura de tresillo escrita.
- **Registro**: el violonchelo baja por el arpegio (si2–mi3–do♯3…) hasta sol2, su nota más grave, y la
  tiene un compás (c. 20). El último *f* no va al agudo: se hunde, con *molto rit.*
- **Cola del piano (c. 20)**: sobre el sol tenido, un giro en terceras (do/mi–si/re–la/do–si/re–do/mi)
  que acaba en el acorde de sol: un eco plagal tras la cadencia.

## 8. El piano

- **Figura**: mano izquierda en octavas, negra con puntillo y corchea picada; mano derecha
  silencio–acorde–acorde–silencio en cada medio compás. Deja libre el tiempo fuerte para la nota
  larga del violonchelo: la célula y el acompañamiento están hechos el uno para el otro.
- **Aceleración en las cadencias** (c. 6, 10, 14, 19): corcheas seguidas y un acorde por corchea.
  Sin cambiar de figura, el piano dice dónde está cada llegada.
- **Variantes**: dos capas en la mano izquierda al empezar la 2.ª parte (c. 7–9), acordes ligados en
  la cima (c. 9), la cola de c. 20.
- **Socio**: casi nunca; el piano es pulso y bajo. Su única frase melódica es la cola final, y por
  eso se oye.

## 9. Tres trucos de oficio

1. **La semicadencia que resuelve en el regreso.** La frase d se para en V y esa V resuelve en la
   primera nota del tema (c. 15, t. 3), en *pp* y con la textura intacta. Técnica: no cerrar antes
   del regreso; que la última dominante del medio sea la puerta.
2. **El bajo al fondo y la melodía arriba, a la vez.** En las dos olas el bajo baja a su registro más
   grave (mi1 en c. 8, fa♯1 en c. 14) mientras la melodía sube. Técnica: preparar la cima con
   movimiento contrario, para que la distancia entre las voces extremas sea máxima en ella.
3. **El regreso se desvía justo donde cerraba.** El tema vuelve literal hasta el punto exacto de su
   primera cadencia (c. 17, t. 3 = c. 3, t. 2) y ahí gira a IV. Luego, cadencia rota y cadencia
   final. Técnica: hacer volver el tema y quitarle el cierre, para que el último cierre sea solo del
   final.

## 10. Por qué es redonda

Una sola célula y una sola figura de piano, hechas para encajar. La 1.ª parte va de I a V sin
pararse, porque su única cadencia en la tónica (c. 3) está disimulada por el bajo. La 2.ª trae dos
olas, la primera más alta, y recoge el tema en *pp* sin costura. Del regreso al final hay tres
llegadas cada vez más fuertes: la desviada (c. 17), la rota (c. 19) y la final (c. 20). Así solo la
última cadencia cierra de verdad.

## 11. Preguntas de discriminación

1. **c. 15: la frase d cierra en sol (cadencia perfecta), se para y el tema vuelve en el tiempo 1 de
   c. 16, en *mf*.** Se pierde la continuidad: el regreso se oye como un da capo abreviado y la
   cadencia de c. 15 compite con la final. Eje: costura y llegadas. Juicio: **seguro**.
2. **c. 19 (t. 1): el bajo va a sol en vez de a mi (cadencia perfecta en lugar de rota).** La obra
   acaba un compás antes, en *f* y en el registro medio del violonchelo, sin el descenso hasta sol2 ni
   la última ampliación. Correcto pero corto: el final no tiene peso. Eje: llegadas. Juicio:
   **probable** (la versión corta no está mal escrita, pero pierde la jerarquía).
3. **c. 9: el piano sigue con sus corcheas picadas en la cima.** Sonaría bien, pero la cima quedaría
   igual que cualquier compás: el único compás donde se para el pulso es el que lo merece. Eje:
   textura. Juicio: **probable** (diferencia de matiz, más fácil de ver en la partitura que de oír).

## 12. Lo bueno frente a lo correcto

| Compás | Qué hace Bach | Qué haría un compositor correcto | Por qué es mejor |
|---|---|---|---|
| 3 | Cierra en sol, pero el bajo sigue (el tetracordo, al doble de velocidad) y la respuesta empieza sobre vi | Cadencia en sol, el bajo para en sol y la respuesta empieza en I | La primera cadencia no detiene la obra; la tónica queda para el final |
| 3 (t. 3) | Respuesta una octava arriba y en *p* | Respuesta en el mismo registro y la misma dinámica | Se oye como respuesta, no como repetición |
| 4–6 | Secuencia en melodía compuesta: dos líneas que bajan a una sexta | Secuencia de arpegios en una sola línea | Las dos líneas llevan solas a la tónica de Re; la cadencia suena inevitable |
| 7 (t. 3) | 2.ª parte sobre el semidisminuido de si, con fa natural | 2.ª parte con el tema en la dominante | Color nuevo con una nota; el tema se guarda para el regreso |
| 8–9 | Escala hasta si4, caída a la3 y salto de décima a do5 | Escala directa hasta do5 | Resuelve la disminuida en el grave y presenta la cima como resolución del si4 |
| 15 | La semicadencia resuelve en el tema, en *pp* | Cadencia perfecta, silencio y tema en el tiempo 1, en *mf* | Regreso sin costura; ninguna cadencia compite con la final |
| 17 (t. 3) | El regreso se desvía a IV justo donde cerraba | Regreso literal con su cadencia y luego una coda | No cierra dos veces seguidas |
| 18–19 | Cadencia rota en *f*, ampliación y descenso a sol2 | Cadencia perfecta en c. 19, *f* | Tres llegadas crecientes; el *f* se hunde en el grave en lugar de rematar arriba |

## 13. Lo que solo se ve leyendo despacio

- **La melodía compuesta de c. 4–6**: las notas largas de cada medio compás forman dos líneas, una
  grave (la3, c. 4 → sol3, c. 5 → fa♯3, c. 6) y una aguda (fa♯4 → mi4 → re4, este tenido en c. 6).
  Siempre a una sexta. La grave llega con una semicorchea y la aguda con una nota larga, de modo que
  las dos se funden en la línea de arriba al cadenciar.
- **El si4 que se queda arriba**: la escala de c. 8 acaba en si4 y la melodía baja hasta la3. El si4
  no resuelve hasta c. 9 (t. 2), en do5: la cima es la resolución, por grado, de una nota que quedó
  colgada un compás antes, con un rodeo por el grave en medio.
- **El bajo de la respuesta, reciclado**: c. 13 tiene el mismo bajo que c. 3 (cuatro notas que bajan,
  largo–corto–largo–corto), una cuarta arriba. La segunda ola de la 2.ª parte empieza como la
  respuesta de la 1.ª.
- **La fase de tiempo 3**: c. 7, 11 y 15 empiezan frase en el tiempo 3. Por eso el regreso, que
  también entra en el tiempo 3, no se oye desplazado: lo raro sería que entrara en el tiempo 1.
