# Schubert: Ungarische Melodie D 817

> Fuente: `repertorio/corpus/schubert-ungarische.ly` (Mutopia, Neue Schubert-Ausgabe) · corpus: `schubert-ungarische` · leída el 14-12-2026 (segunda pasada, revisada contra la fuente)

## 1. Identidad

- **Autor y obra**: Franz Schubert, *Ungarische Melodie* D 817 (fechada el 2-9-1824), piano solo.
- **Carácter**: danza húngara lenta, melancólica, con el acento a contratiempo. Va de *pp* a *ff*,
  pero vive en *p* y *pp*; cada *f* dura poco.
- **Tempo y compás**: Allegretto, negra = 76 (el del envoltorio), 2/4.
- **Duración**: 103 compases escritos, unos 2 min 45 s. La fuente pone una barra de repetición al
  final del c. 24 (`:|.`): los c. 1–24 se tocan dos veces. El corpus no la despliega; con ella son
  127 compases, unos 3 min 20 s.
- **Tonalidad**: si menor; acaba en si mayor.
- **Lo que no se ve en el texto**: las apoyaturas (c. 13–14, 25–36, 42, 46, 61–62, 73–76, 81–84, 92),
  que `partitura_texto.py` omite, y la segunda voz de la mano derecha, que el texto une con la
  primera (c. 13–14, 26, 28, 36, 44, 48, 61–62): hay que mirar la fuente. No hay pedal escrito.

## 2. Mapa

| Sección | Compases | Función | Tonalidad | Qué es |
|---|---|---|---|---|
| A (se repite) | 1–24 | inicio, apretado (1) | si m → Re → fa♯ m → Fa♯ | 10 c. que suben por el acorde de tónica (1–10); 4 de bisagra: la célula en Re y el compás quieto (11–14); 10 en fa♯, menor y luego mayor (15–24) |
| B1 | 25–36 | medio, suelto (3) | La7 → si m → la m/do → Re7 | Tres bloques de 4 c. del mismo modelo; la melodía en terceras baja un grado, el bajo sube |
| B2 | 37–48 | medio, clímax | Sol → mi m | Un cuarto bloque, en Sol y *pp*, que sube (37–40); el modelo se rompe en un arpegio a re6 y una bajada con apoyaturas (41–44); la misma bajada una octava abajo en *ff* (45–48) |
| A′ | 49–72 | regreso, apretado (1) | mi m → Sol → si m → Si | A en la subdominante: el camino que llevaba a la dominante llega a la tónica. Los c. 49–56 una quinta abajo; desde c. 57, una cuarta arriba |
| B′ | 73–88 | final (2) | Si (pedal) | El ritmo de B1 y la bajada de B2, fundidos sobre el pedal de tónica, desde do♮5; dos veces, en *f*–*ff* y en *pp* |
| Coda | 89–103 | final (2) | Si | Dos cadencias con la subdominante con sexta añadida; luego el acorde de Si baja por inversiones sobre si1 |

Tres bloques de 24 compases (A, B, A′) y dos finales más cortos (16 y 15). **Por qué así**: en una
danza cuya figura de acompañamiento no cambia nunca, la forma la lleva la cuadratura de los bloques;
cada 24 compases cambia algo grande (material o tonalidad), y los dos finales, más cortos, se oyen
como despedida. El regreso (c. 49, 48 %; con la repetición, 57 %) está en la subdominante; si menor
vuelve en c. 63 (61 %) y desde ahí el bajo ya no se va de si.

## 3. El tema

- **Célula**: semicorchea con puntillo (nota tenida o silencio), una fusa de anacrusa y una corchea
  acentuada que se liga por encima del tiempo siguiente. La melodía no ataca nunca en el tiempo:
  ataca la fusa y la segunda corchea, justo donde la mano izquierda pone su acorde. **Por qué
  funciona**: melodía y acorde acentúan juntos la parte débil y el bajo queda solo en la fuerte; el
  acento húngaro está en la textura entera, no solo en la melodía, y nadie tiene que forzarlo.
- **La subida y la meseta**: cada 2 compases la nota tenida sube por el acorde de tónica, si4
  (c. 1–2), re5 (c. 3–4) y fa♯5 (c. 5–6), con *cresc.* de *pp* a *f*, sobre seis compases de tónica.
  Luego fa♯5 se queda arriba cinco compases (c. 5–9) mientras la armonía va a la dominante y vuelve.
  **Por qué**: con el bajo quieto, la nota que sube es el único acontecimiento y el oído la sigue
  entera; fa♯, nota común de tónica y dominante, sostiene el *f* sin inventar una cima nueva.
- **Por qué 10 compases**: tres escalones de 2 (6 c.) más dominante y tónica (4). En 8 compases solo
  cabrían dos escalones, y el tercero (fa♯) es el que trae el *f*: la frase se alarga para tenerlo.
- **El enlace empuja por grados**: el segundo compás de cada unidad acaba con cuatro semicorcheas que
  llevan por grado conjunto a la nota siguiente (c. 2: si–fa♯–si–do♯ → re5; c. 4: si–si–re–mi → fa♯5).
  Desde c. 6 los enlaces bajan: la subida ha terminado.
- **Cima**: la♯5 en c. 8, en el enlace sobre la dominante (la♯–sol–fa♯–mi). El la♯–sol es una
  segunda aumentada: el color húngaro sale en el enlace, no en la célula.
- **El tema no cadencia con si arriba**: c. 8 → 9 es dominante–tónica, pero con re5 y fa♯5 en la
  melodía. La llegada fuerte de A es en fa♯ menor (c. 15); la tónica con si arriba como llegada no
  aparece hasta c. 63, en el regreso.
- **Re mayor como bisagra (c. 11–12)**: la célula en Re, *p*, tras el VI de c. 10. Re es el III de si
  menor y el VI de fa♯ menor: la modulación se hace por un acorde común, sin dominante de paso.
- **El compás quieto (c. 13–14)**: la4 repetido con apoyatura de si4, *staccato* en la mano
  izquierda, *pp*, sobre la cuarta y sexta y el Do♯7 de fa♯ menor; debajo, una segunda voz (fa♯4)
  sincopada (§13). **Por qué**: lo correcto sería un *cresc.* hacia la tonalidad nueva; la caída de
  dinámica hace que el *mf* de c. 15 suene como llegada con muy poco.
- **Bajo**: si2 en c. 1–6 y 9–10, fa♯2 en 7–8, re3 en 11–12, do♯3 y si2 en 13–14 y fa♯2 de c. 15 a
  c. 24 (con do♯2 a mitad de c. 20 y 22). El color lo pone el acorde de la segunda mitad del compás:
  el semidisminuido sobre el pedal con *ffz* (c. 16, 18), el Do♯7 (c. 20, 22).
- **De menor a mayor (c. 19)**: fa♯ menor cuatro compases, Fa♯ mayor seis, en *pp*. **Por qué**: Fa♯
  mayor es a la vez llegada y dominante de si, así que A puede repetirse (c. 24 → 1) y desembocar en B
  (c. 24 → 25) sin un compás de enlace.

## 4. Qué vuelve y cómo

| Regreso | Compases | Clase | Qué cambia y por qué |
|---|---|---|---|
| A repetida | 1–24 | literal (barra de repetición) | Nada; el corpus no la escribe |
| Unidades internas de A | 17–18, 21–22 | casi literal | Repiten 15–16 y 19–20; cambia la primera nota (do♯5 en c. 17, el acorde fa♯–la♯ en c. 21), lo justo para que la segunda vez no sea un calco |
| Bloques de B1 | 29–32, 33–36 | secuencia | El modelo de 25–28 un grado más abajo en la melodía y un grado más arriba en el bajo |
| Cuarto bloque | 37–40 | variado | El ritmo de B1 (c. 37, 39) en Sol, *pp*, con la mano izquierda una octava arriba y la nota acentuada que sube (si5, c. 39) |
| Bajada de B2 | 45–48 | a la octava baja | 41–44 en *ff*: el arpegio de Sol se vuelve el de mi menor (c. 45) y la bajada suena una octava abajo, con el bajo en sol2 |
| A′ | 49–72 | transportado y reescrito de registro | A en la subdominante. Los c. 49–56 una quinta abajo (empieza en si3–mi4), con el acorde de la mano izquierda reducido a dos notas; desde c. 57 una cuarta arriba (llega a do♯6, c. 64). Empieza en *p* (A, en *pp*) y acaba con *cresc.* hacia *f* (A acababa en *pp*): ya no hay repetición y empuja hacia B′ |
| B′ | 73–80 | derivado | El ritmo de c. 25 y la bajada de c. 42, alternados, sobre el pedal de si |
| B′ repetido | 81–88 | literal, con la textura | Solo la dinámica: *f*–*ff* → *pp*; el último compás cambia el salto si3–si4 por el acorde *dolce* |
| Coda | 93–94, 95–102 | variado | 89–90 otra vez; luego la misma unidad de 2 compases, una inversión más abajo cada vez |

Sin contar la barra de repetición, la mitad de la obra (unos 50 compases) es material que ya ha
sonado. **Por qué no cansa**: lo que vuelve literal es el ritmo, que es el carácter de la danza; lo
que cambia en cada regreso es el registro o la función (A′ va a casa en vez de irse; B′ es un lamento
sobre la tónica en vez de un viaje).

## 5. Costuras

- **c. 10 → 11**: terceras que bajan (mi–re–do♯–si sobre do♯–si–la–sol), el bajo de si a sol y a re,
  *decresc.* La tónica se deja por su sexto grado: la frase se va, no se cierra.
- **c. 14 → 15**: Do♯7 y fa♯ menor; el *mf* cae en la fusa de c. 15, no en el tiempo, y la célula salta
  ahora una octava. La intensidad sube ensanchando un intervalo, sin material nuevo.
- **c. 24 → 1** y **c. 24 → 25**: el mismo Fa♯ sirve de dominante para repetir y de bisagra para salir.
  Hacia B1 la costura es brusca a propósito (*pp* → *f*, La7, ritmo nuevo): un cambio de escena
  rapsódico. Lo une el do♯3, que se queda en el acorde de la mano izquierda, y el la♯ que baja a la♮.
- **c. 36 → 37**: Re7 y Sol, *fz* → *pp*: la primera cadencia perfecta del medio, y la mano izquierda
  sube una octava para todo B2. La llegada se oye como apertura, no como golpe.
- **c. 44 → 45**: Si7 y mi menor en *ff*, pero en primera inversión: el bajo cae de si3 a sol2. Es un
  golpe abierto, no un cierre (§12).
- **c. 48 → 49**: el re♯4 de la voz interior de c. 48 resuelve en el mi4 con que empieza el tema. El
  regreso arranca en el registro donde acabó el *ff*, en *p*, con el bajo por fin en mi, en estado
  fundamental. La costura no se oye porque el tema empieza resolviendo la sensible de la sección
  anterior.
- **c. 56 → 57**: el sol4 resuelve abajo, en la octava vieja, y la fusa salta a mi5 para seguir en la
  nueva (§13). El acorde de la mano izquierda recupera ahí su tercera nota (mi4).
- **c. 62 → 63**: Fa♯7 y si menor en *mf*: la tónica vuelve a mitad del regreso, sin pararse.
- **c. 71 → 73**: donde A se apagaba (*pp*, c. 23), A′ hace *cresc.* (c. 71) y B′ entra en *f* con el
  bajo quieto en si y la melodía que sube medio tono (si4 → do5). La costura brusca de c. 24 → 25 se ha
  vuelto preparada: ya no hay viaje, hay que llegar.
- **c. 80 → 81** y **c. 88 → 89**: el salto si3–si4 lleva a la repetición en *pp*; en el mismo sitio,
  c. 88 pone el acorde de Si *dolce*, y el bajo deja el si2 por primera vez desde c. 70 (→ mi2).

## 6. Tensión y cima

- **Cima de registro**: re6 en c. 41–42 (40 %; con la repetición, 51 %), con una apoyatura de mi6.
  Llega por un arpegio de Sol en *staccato* en un solo compás (re5–sol5–si5–re6): la subida del tema,
  comprimida de seis compases a uno. Y está en *pp*.
- **Cima de dinámica**: dos *ff*, los dos en el registro medio y con el bajo más grave que el de
  alrededor. El primero en c. 45 (44 %), cuando la bajada de la cima se repite una octava abajo y el
  bajo cae a sol2. El segundo en c. 77 (75 %), sobre do♯4, la dominante sobre el pedal de tónica.
- **Por qué el agudo va en *pp***: en el piano, re6 con la mano derecha sola es brillo, no peso; un
  *ff* ahí sonaría delgado. El *ff* va donde el instrumento es lleno. Es un eco al revés: la
  repetición es más fuerte y más grave que el original.
- **Ejes casi separados**: la única coincidencia de agudo y acento es el *ffz* sobre do♯6 en c. 64 y
  66, la segunda nota más aguda de la obra, y dura un tiempo.
- **La cima protegida**: ninguna nota supera re6; el regreso está escrito para que no lo haga (§13).
- **Armonía**: el punto más lejano es la menor sobre do (c. 33–36), el ii de Sol, que respecto a si
  menor es el color napolitano. El bajo, que subía la2–si2, no sigue a do3: baja a do2, el más grave
  hasta entonces. La región más lejana tiene el bajo más hondo. Ese do vuelve como color: do♮ sobre
  Si7 (c. 44, 48) y do5 sobre el pedal de si (c. 73, 81).
- **La segunda aumentada**: siempre en los enlaces hacia la dominante (la♯–sol, c. 8; re♯–do, c. 56;
  do–re♯ en la voz interior, c. 44 y 48), nunca en la célula.

## 7. Final

- **La tónica como suelo**: desde c. 63, si suena en el bajo en 37 de los últimos 41 compases; solo
  salen los acordes de mi y fa♯ de c. 89–90 y 93–94.
- **B′ (c. 73–88): el medio vuelve a casa.** El material de B, que había sonado sobre La7, do y Sol,
  vuelve sobre el pedal de si, como la segunda idea de una reexposición (`obra-completa.md` §7). La
  línea baja de do♮5 a si3 en 8 compases, alternando el ritmo de B1 (c. 73, 75, 77) y la bajada con
  apoyaturas de B2 (c. 74, 76): Si con do♮ (♭9), mi menor en segunda inversión, la dominante sobre la
  tónica en *ff* (c. 77), un septillo (c. 78, el único ritmo irregular de la obra) y si3. Después, los
  mismos 8 compases en *pp*: el eco convierte el lamento en despedida.
- **Por qué do natural**: es la nota más disonante posible sobre el pedal sin mover el bajo, el color
  frigio de la danza y el recuerdo de la región de do.
- **Coda (c. 89–103, 15 %)**: dos cadencias perfectas con la subdominante con sexta añadida
  (mi–sol♯–si–do♯ – Fa♯7 – Si; c. 89–92 y 93–96). Luego cuatro unidades de 2 compases sobre si1:
  tónica con la subdominante (c. 95–96), con la dominante (97–98, 99–100) y sola (101–102). La voz de
  arriba baja por el acorde de Si: si4, fa♯4, re♯4–do♯4 y si3 (c. 95, 97, 99–100, 101); el 3–2–1 llega en
  los dos últimos escalones. *Dim.* desde c. 96 hasta el calderón.
- **Rimas con el comienzo**: el tema subía por el acorde de si menor cada 2 compases, *pp* → *f*; la
  coda baja por el acorde de si mayor cada 2 compases, en *dim.* El ritmo de la coda es el de B; la
  célula del tema no vuelve después de c. 72. **Por qué**: A′ ya ha sido el regreso; un tercer tema en
  la tónica sería un estribillo de más. El final se hace con lo que se ha oído menos.

## 8. La mano izquierda

- **Bajo en el tiempo, acorde a contratiempo** (c. 1–88, el 85 %): corchea de bajo y corchea de acorde,
  dos veces por compás, sin interrumpirse. Es un «oom-pah», y funciona por tres razones:
  - la melodía acentúa la misma parte débil que el acorde, de modo que el «pah» forma parte del tema;
  - la armonía cambia muy despacio, y el color lo pone el acorde de la segunda mitad del compás
    (c. 10, 14, 16, 20, 36, 38, 40);
  - el registro marca la forma: baja a do2 en la región más lejana (c. 33–36), sube a sol3–si3 (en
    clave de sol) para B2 (c. 38–44), cae a sol2 en el *ff* (c. 45), sube a mi3 en el regreso y baja a
    si1 en la coda (c. 95).
- **El acorde se adelgaza por registro**: en c. 49–56 la melodía baja a si3–mi4 y el acorde pierde una
  nota (sol3–si3); en c. 57, cuando la melodía sube, recupera el mi4. El acompañamiento deja sitio a la
  melodía en vez de chocar con ella.
- **Articulación**: *staccato* en los compases quietos (13–14, 61–62) y acentos en el bajo en los
  *ffz* (16, 18, 64, 66).
- **Coda** (c. 89–103): la mano izquierda deja el acorde y toca octavas quebradas (mi2–mi3, fa♯2–fa♯3,
  si1–si2) en cada corchea. El cambio de figura dice «esto ya no es la danza». Último compás:
  si1–fa♯2–si2 con calderón.
- **Socio**: la mano izquierda nunca canta. La segunda voz está en la derecha: terceras y sextas bajo
  la melodía (c. 6, 10, 20, 22 y todo B) y la voz sincopada de c. 13–14.

## 9. Tres trucos de oficio

1. **El regreso en la subdominante, con la octava elegida por tramos.** A va de si menor a la
   dominante; A′ es A en mi menor y, por el mismo camino, llega a Si. El medio ya había llevado a mi
   menor, así que el regreso empieza donde estaba la música. La octava cambia a mitad: una quinta abajo
   mientras dura el tramo con la nota más aguda de A, una cuarta arriba después. Técnica: reexponer
   desde la subdominante y elegir el registro de cada tramo para no superar la cima reservada
   (`obra-completa.md` §7).
2. **Tres bloques iguales y un cuarto que se tuerce.** B1 son tres bloques de 4 compases del mismo
   modelo; la melodía baja un grado y el bajo sube (la, si, do, re). El cuarto (c. 37–40), en la
   tonalidad nueva y en *pp*, sube, y en el siguiente (c. 41) el modelo se rompe en el arpegio de la
   cima. Técnica: un medio que avanza con una sola unidad; tres enunciados hacen una regla, el cuarto la
   tuerce y el quinto ya no llega.
3. **La cima en *pp* y el *ff* una octava más abajo** (c. 41–44 frente a 45–48). Técnica: separar la
   cima de registro de la de dinámica; lo fuerte, más grave y con más bajo.

Un cuarto: **sembrar el ritmo del contraste en una voz interior del tema** (c. 13 → c. 25, §13).

## 10. Por qué es redonda

Tiene dos ideas rítmicas, la célula a contratiempo y la síncopa corchea–negra–corchea, y las dos
acentúan la misma parte débil: la segunda es la primera ampliada al compás. La mano izquierda hace lo
mismo durante 88 compases, y por eso cada cambio de su registro se oye como un acontecimiento. El
regreso no repite el viaje: lo traslada a la subdominante para que acabe en casa, y reparte sus octavas
para no tocar la cima. La cima de registro y la de dinámica no coinciden, así que el medio tiene dos
momentos fuertes sin un clímax que rompa la danza. El final usa el material de B sobre la tónica y baja
por el acorde que el tema subía.

## 11. Preguntas de discriminación

1. **B′ repetido en *f*–*ff* (c. 81–88) en lugar de en *pp*.** Es la repetición literal más simple. El
   último golpe fuerte quedaría justo antes de la coda *dolce*, que empezaría con un corte en vez de
   con una llegada; con el *pp*, el *ff* de c. 77 es el último y los 16 compases sobre el pedal empiezan
   la despedida. Las notas son las mismas. *Eje: llegadas. Probable: un juez que solo compare notas
   dará las dos por iguales.*
2. **A′ entero una cuarta arriba, sin el cambio de octava de c. 57.** Es lo que haría un compositor
   correcto al «transportar el regreso a la subdominante». El la♯5 de c. 8 se convertiría en re♯6
   (c. 56), por encima de re6, que dejaría de ser la cima; y el regreso empezaría en mi5, muy por encima
   de donde acaba el *ff* (c. 48), con un salto en la costura. *Ejes: registro y costura. Seguro en lo de
   la cima (se mide); probable en el oído.*
3. **B′ empieza en do♯5 y no en do♮5 (c. 73 y 81).** Es la nota de la escala de Si mayor. Se pierden la
   disonancia sobre el pedal, el recuerdo de la región de do (c. 33–36) y su resolución, el do♯ de los
   acordes de la coda (c. 89, 93, 96): el lamento sonaría a escala mayor. *Eje: color. Seguro.*

## 12. Lo bueno frente a lo correcto

| Compás | Qué hace Schubert | Lo correcto pero mediocre | Por qué es mejor |
|---|---|---|---|
| 1–10 | Tres escalones por el acorde sobre seis compases de tónica, y meseta en fa♯5: frase de 10 | Frase de 8 con dos escalones, cada uno con su acorde, y cadencia en si en c. 8 | La subida se oye entera porque es lo único que pasa; el tercer escalón trae el *f* y la meseta lo sostiene |
| 13–14 | *pp*, notas repetidas y *staccato* justo antes de la llegada en *mf* | *Cresc.* y la célula en secuencia hacia fa♯ | La caída hace grande la llegada con poco, y la voz interior siembra el ritmo de B |
| 19–24 | Fa♯ menor pasa a Fa♯ mayor en *pp* | Cadenciar en fa♯ menor y añadir un enlace hacia si | El mayor es llegada y dominante a la vez: sirve para repetir A y para entrar en B sin compás de más |
| 25–41 | Cuatro bloques del mismo modelo: tres que bajan y uno en Sol que sube y se rompe | Un quinto bloque (la secuencia hasta Si) o un tema nuevo para el medio | La regla se oye, se tuerce y se abandona a tiempo; el medio no necesita material nuevo |
| 41–48 | Cima re6 en *pp*; el *ff* una octava abajo, con el bajo en sol2 | *ff* en la cima y eco *p* abajo | Lo fuerte va donde el piano es lleno; el agudo queda como luz y la danza no se rompe |
| 45 | El *ff* cae en mi menor en primera inversión | Mi menor en fundamental: cadencia completa | Guarda la fundamental para el regreso (c. 49): el *ff* es golpe y el tema, llegada |
| 49–57 | A′ una quinta abajo hasta c. 56 y una cuarta arriba desde c. 57 | Todo A′ en la misma octava | Una cuarta arriba supera la cima (re♯6); una quinta abajo deja el *mf* y los *ffz* en el grave, apagados. Por tramos, la costura de c. 49 es continua y la cima queda intacta |
| 73–88 | El final es B fundido sobre el pedal, desde do♮5 | Un último A en la tónica, como estribillo, y una coda nueva | Reconcilia el medio con la tónica con el material menos gastado; suena a despedida, no a repetición |

## 13. Lo que solo se ve leyendo despacio

- **El ritmo de B ya está en A.** La segunda voz del compás quieto (fa♯4, c. 13) va en corchea, negra,
  corchea ligada: el ritmo exacto con que empieza B1 en c. 25 (mi4–sol4), y el de todos sus compases
  impares hasta c. 39. Ese ritmo es la célula ampliada: la nota larga empieza también en la segunda
  corchea y cruza la parte fuerte, pero una vez por compás y no una por tiempo. B suena nuevo y es el
  tema a otra escala.
- **El cambio de octava se hace dentro de la célula.** En c. 57 el sol4, que resuelve el la4 de c. 56,
  se queda abajo, y es la fusa la que salta (sol4 → mi5) para que la corchea caiga en sol5–si5. La
  resolución se hace donde se esperaba y el registro nuevo llega con el salto que la célula ya tiene.
- **El regreso está escrito para no tocar la cima.** El tramo con la♯5 (c. 8), una cuarta arriba, daría
  re♯6; Schubert lo pone una quinta abajo (re♯5, c. 56) y solo sube a la octava de arriba en c. 57,
  cuando ya ha pasado. Desde ahí lo más agudo es do♯6 (c. 64, 66). Re6 sigue siendo la cima de la obra.
- **La altura original del tema solo vuelve al final del regreso.** Las notas de c. 1 (fa♯4–si4) no
  suenan en ningún compás de A′ hasta c. 71–72, y entonces son idénticas, sobre Si mayor: el acorde de
  la mano izquierda cambia una nota (re → re♯). Y A había cerrado igual, con la célula en su forma más
  simple, la cuarta, en la dominante (do♯4–fa♯4, c. 23–24). Los dos bloques de 24 acaban con la célula
  desnuda.
- **El salto de la anacrusa mide la intensidad.** Cuarta (c. 1), sexta (c. 3), quinta (c. 5), octava en
  la parte de fa♯ (c. 15, 19) y cuarta otra vez al cerrar (c. 23). La célula se tensa y se relaja sin
  cambiar de ritmo.
- **La bajada de B′ corrige su propia nota.** Empieza en do♮5 sobre el pedal (c. 73, el do de c. 33–36
  convertido en ♭9) y acaba en do♯4 (c. 76–77), justo donde cae el *ff*: una octava disminuida que
  cambia el do ajeno por el de la escala. La coda confirma el do♯ dentro de la subdominante (c. 89, 93).
