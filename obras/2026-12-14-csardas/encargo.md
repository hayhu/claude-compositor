# Encargo: Csárdás

> F0. Lo que pidió el usuario y lo que se decidió (por azar o por criterio). Una línea por campo.
> Modo autónomo: cada decisión que el usuario habría tomado lleva su motivo.

| Campo | Valor | Origen |
|---|---|---|
| Plantilla instrumental | violonchelo y piano (`violonchelo-piano`) | usuario (encargo) |
| Estilo | romántico tardío «a la húngara» (verbunkos de concierto: Liszt, Brahms, Popper, Monti; bordones y cadencias modales de Bartók) | encargo (modelos de técnica) |
| Carácter / tipo | **csárdás**: *lassú* lento, rapsódico y ornamentado, con *rubato* escrito; *friss* rápido que acelera en oleadas hasta el final | usuario (encargo) |
| Tonalidad | **sol menor** (escala «gitana»: Sol La Si♭ Do♯ Re Mi♭ Fa♯); *friss* II en **Si♭ mayor** (III); *Meno mosso* en **Re mayor** (V mayor, mediante cromática de Si♭), con el Si♭ conservado (mayor armónico); coda en **Sol mayor** | usuario (menor, no mi menor, no del catálogo) + criterio: sol menor no se ha usado nunca. Es la tonalidad del violonchelo para la csárdás: la tónica y la dominante son las cuerdas al aire Sol y Re (el bordón sale solo), y la subdominante, la cuerda Do. La escala gitana de sol tiene sus dos 2.as aumentadas (Si♭–Do♯ y Mi♭–Fa♯) en la misma posición de mano sobre las cuerdas Sol y Do, una 5.ª más abajo (ver `tematico.md`) |
| Compás | *lassú* en **4/4**; *friss* en **2/4** | `caracteres.md` §5.3 (2/4 o 4/4) + criterio: el 4/4 deja respirar el *rubato* escrito (grupos irregulares, puntillos dobles); el 2/4, el pulso de danza con el acento en la 2.ª parte |
| Tempo | *Lento, rubato* ♩ = 58 (con escalones de agógica escritos); *friss* en oleadas: *Allegro* ♩ = 126 → 138, *Più mosso* ♩ = 144, *Meno mosso, quasi lento* ♩ = 84, *Tempo I* ♩ = 138 → *accelerando* → 160, *Presto* ♩ = 176 | `caracteres.md` §8.2 (*lassú* ♩ = 56, *friss* ♩ = 144) + Monti (bloques de tempo) |
| Duración objetivo | ≈ 2 min 50 s (116 compases: 16 de *lassú* en 4/4 y 100 de *friss* en 2/4) | usuario: «unos 3 minutos»; el perfil dice que 2:55 ya le sonó «algo largo» y que el Rondó (2:55) le gustó: me quedo algo por debajo |
| Forma | ***Lassú*** (introducción a capriccio · tema · el tema en el piano · ascenso rapsódico · cadenza que acelera) → ***Friss*** en cuatro oleadas (I sol menor · II Si♭ mayor · *Meno mosso* en Re · III sol menor con el clímax) + *Presto* en Sol mayor | usuario (*lassú* + *friss* en oleadas) + Monti (bloques de tempo con frenazos) |
| Imagen poética | «Una oración sin palabras»… que termina bailando: el *lassú* es un *hallgató* («canción para escuchar», no para bailar); el *friss* es la misma oración, acelerada hasta la danza | semilla (imagen 14), aceptada y girada hacia la danza |
| Recurso firma | **El armónico fantasma de la cuerda Sol.** La tónica es la cuerda Sol al aire, y su 5.º armónico natural es un **Si♮** (Si4): la 3.ª mayor que la tonalidad menor niega. Tres veces el violonchelo deja vibrar el Sol al aire sobre un bordón de 5.ª vacía y toca su armónico, Si♮4: al final del tema del *lassú* (fantasma, sin explicar: el piano lo borra con Si♭), en la cadencia plagal del *Meno mosso* (como 3.ª de Sol mayor, el IV de Re) y al empezar la coda (como 3.ª de la tónica: Sol mayor). En la coda el Si♮ entra en la propia célula: Si♭–Do♯–Re pasa a Si–Do♯–Re | criterio del compositor (encargo: «un gesto que sea solo de esta obra»); sustituye a la semilla tirada |
| Modo | autónomo | usuario (encargo) |

## Petición literal del usuario (vía coordinador)

> Una **Csárdás para violonchelo y piano**, de unos 3 minutos, con dos personajes: un *lassú* lento,
> rapsódico y ornamentado, a la manera de la cuerda «verbunkos», con *rubato* escrito; un *friss*
> rápido que acelera en oleadas hasta el final. Tonalidad menor, distinta de mi menor y de las del
> catálogo reciente.
>
> Método obligatorio (`composicion-global.md`): idea germinal y tabla «de dónde sale cada tema» (el
> *friss* sale del *lassú* transformado); la promesa, con pocas apariciones y solo en los puntos
> estructurales; línea de fondo y escalones de registro (la nota más aguda, reservada para el clímax);
> matriz de contraste; particella completa revisada con las 5 preguntas antes de la textura.
>
> Contra la «superficie de catálogo»: escala húngara o gitana con cuidado en su resolución; cadencias
> modales (♭VII–i, frigia), pedales de bordón, mediantes cromáticas; ninguna cadencia repetida igual;
> como máximo un Cad64 en toda la obra. El piano, sin fórmulas clásicas: *cimbalom* en el *friss*
> (notas repetidas, trémolo de bordón, acordes con apoyatura) y acordes de «tárogató» en el *lassú*
> (arpegios lentos y respuestas improvisadas en los silencios del violonchelo); cada sección con una
> figura distinta. El violonchelo: el *lassú* en las cuerdas Do y Sol, con *portamenti* y ornamentos
> escritos; el *friss* con *spiccato*, dobles cuerdas, bariolaje, *pizz.* de mano izquierda donde sea
> tocable y armónicos; virtuosismo dosificado y tocable. Un gesto que sea solo de esta obra.
> Licencias, con moderación y con justificaciones verdaderas. Sin F9: la crítica la lanza el
> coordinador. Sin commit, sin tocar herramientas ni el catálogo.

## Semillas tiradas y descartadas

`python -c "import random; print(random.randint(1, 20), random.randint(1, 20))"`, el 14-12-2026. El
usuario fijó carácter, plantilla, forma (*lassú* + *friss*), modo (menor) y duración.

- Imagen: `randint(1, 20)` → **14, «Una oración sin palabras»** → aceptada. Es exactamente lo que es
  un *lassú hallgató*: una canción que no se baila, para escuchar. El giro: la oración se acelera
  hasta volverse danza, que es el arco del *friss*.
- Recurso firma: `randint(1, 20)` → **16, «Cadencia rota que lleva al clímax»** → descartada: el
  encargo pide un gesto que no sea del catálogo, y una cadencia rota es justo eso. No se pierde del
  todo: la oleada II acaba en una cadencia rota hacia la mediante cromática (V7 de Si♭ → Re mayor),
  que abre el *Meno mosso*, no el clímax.
- Tonalidad: no se tira. El encargo excluye mi menor y las del catálogo (si, re, la, do y mi menor
  ya están; fa♯ menor fue el episodio C del Rondó). Quedan sol, do♯, fa, si♭ y sol♯ menor; de ellas,
  solo sol menor tiene la tónica y la dominante en cuerdas al aire del violonchelo, que es lo que
  pide el bordón del género.

## Comprobación contra el catálogo

- Últimas 3 obras: Humoresque en fa (fa mayor, 2/4, ABA'), Tarantela en mi menor (mi menor, 6/8,
  sonatina), Rondó brillante (la mayor, 2/4, rondó).
- **Tonalidad**: sol menor no se ha usado nunca. Sol mayor solo está en la Romanza en sol (a la
  manera de Dvořák), y aquí solo es la coda.
- **Forma**: *lassú*–*friss* en oleadas no se ha usado nunca.
- **Compás**: 4/4 → 2/4. El 2/4 coincide con el Rondó y la Humoresque, pero el personaje es otro
  (acento en la 2.ª parte, bloques de tempo).
- **Recurso firma**: el armónico como promesa no se parece a ninguno. **Riesgo vigilado**: el Rondó
  usó una «promesa» (el Fa♮) que se gastaba; aquí la promesa (Si♮) suena solo 3 veces más la
  resolución final, y nunca entre medias: en sol menor no hay V/iv (Sol mayor) fuera de esos puntos,
  y el Re mayor del *Meno mosso* conserva el Si♭ (mayor armónico) para no gastarla.
- **Clímax**: Tarantela rítmico, Humoresque armónico, Rondó textural. Aquí será **temático**: el
  tema del *lassú* vuelve, *ff*, en lo más agudo del violonchelo, por encima del motor del *friss*
  (los dos personajes a la vez, a dos velocidades).
- **Riesgo de parecido**: la *Danza húngara* n.º 1 de Brahms también está en sol menor. No se toma
  nada de su tema (que baja desde el 5.º grado por grados en negras); nuestra célula sube por la
  2.ª aumentada en ritmo lombardo. Se comprobará con `no_copia.py` si hay duda.
