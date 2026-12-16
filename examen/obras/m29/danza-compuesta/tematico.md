# Material temático: La carta sin enviar

> F5. Candidatos en `candidatos/` (`temas.py` → `tema-a.ly`, `tema-b.ly`, `tema-c.ly`; potencial en
> `potencial.py` → `potencial-*.ly`), compilados y analizados (0 errores). Ancla en `ancla/` (kits ciegos, la clave
> fuera de `kits/`); juicios en `juicios.jsonl` de esta carpeta (no se escribe fuera de ella en el examen).

## Motivo (el elegido, B)

- Ritmo: anacrusa de dos corcheas y, en el compás, corchea–corchea–corchea | negra acentuada–corchea (el largo–corto de la tarantela en la 2.ª mitad).
- Intervalos: la nota que gira es el Re5 (5̂): bordadura doble Mi♭–Re–Do♯–Re (el Do♯ es la promesa: el ♯4̂, vecino cromático), y después la caída por grados Do–Si♭–La–Sol.
- Carácter: una pluma que se atasca en una palabra (el giro sobre el Re) y luego corre hacia abajo.

## Línea de fondo y miembros

- Notas que se prolongan en la primera frase: Re5 (c. 1 y 3, girado por sus dos vecinos) y Sol (c. 2 y 4, metas).
- Ámbito de la primera frase: Sol4–Re5 en c. 1–4 (estrecho); se abre en la continuación (Sol5–Do6, c. 5–6) con el salto de octava Sol4–Sol5 del c. 4 como bisagra.
- Miembros: 2 + 2 | 4 (oración, P3): idea básica (c. 1–2, i → i), su versión sobre V (c. 3–4, V → i), continuación que sube por secuencia (c. 5–6: el giro trasladado a Sol5 y La5) y cadencial (c. 7–8, SC).
- Qué se repite y qué cambia: c. 3 = c. 1 sobre V (cambia la armonía y el final, La en lugar de Si♭); c. 9–14 = c. 1–6 (cambia el portador: el piano canta); cambia la cadencia (c. 15–16, CAI con Si♭ arriba).
- La cima: Do6 (c. 6, f), ganada por la secuencia Sol5 → La5 → Do6; vuelve con el tema (c. 14 y 38). La cima de la obra es otra (Mi♭6, c. 30, el clímax), fuera del tema.

## Candidatos (cada uno, como dúo)

| # | Enfoque | Bajo (`tipo`, salida → meta) | ¿Se reconoce en 2 s? | Saltos: ¿de maestro? | Dúo en banda | Descartado por |
|---|---|---|---|---|---|---|
| A | la célula Sol–Sol–La–Si♭–La sube un grado cada vez (escalera) | mixto, Sol2 (pedal) → Re2 | sí (el ritmo) | sí: pocos, el 6.ª Re–Si♭ | dudosa: escalera literal (ritmo fijo, altura +1) | el ancla (1 de 4) |
| B | giro sobre el Re (Mi♭–Re–Do♯–Re) y caída; secuencia en la continuación | mixto, Sol2 → Re2 (Fa♯ y Si♭ de inversiones) | sí (el giro cromático) | sí: la 8.ª Sol4–Sol5 como bisagra | sí: oblicuo sobre el giro, contrario en c. 4–6 | — (elegido) |
| C | nota repetida y salto de 8.ª a contratiempo, escala que baja | mixto, Sol2 → Re2 | sí | gesto de estudio repetido (salto + escala en c. 1, 3, 5, 6) | no: superficie siempre en movimiento sobre un acorde por compás | el ancla (1 de 4) y el evaluador (Δ −0,93 frente a B; bajo −1,50) |

## Potencial de desarrollo (aviso de riesgo, no filtro)

| # | Alturas distintas de la cabeza | Cambios de dirección | Fragmentación (4 c.) | Secuencia (2 eslabones) | Modo o registro | ¿Riesgo? |
|---|---|---|---|---|---|---|
| A | 4 (Sol La Si♭ + Do♯ Re) | 2 | sí (`potencial-a.ly` c. 1–4) | sí, por 4.as | sí (si♭ mayor) | no |
| B | 4 (Mi♭ Re Do♯ + Si♭) | 3 | sí: el giro solo, encadenado (c. 2–4) | sí, por 2.as (Fa–Mi–Re♯–Mi, Sol–Fa♯–Mi♯–Fa♯) | sí (si♭ mayor) | no |
| C | 3 (Re Do Si♭) | 1 | sí | sí | sí | casi (3 alturas) |

## Ancla (`eleg.ancla`)

Temas reales: `chaikovski-op37-8` (Las estaciones, «Agosto», scherzo en 6/8, si menor → sol menor; c. 1–16) y
`schumann-op68-36` (Álbum para la juventud n.º 36, 6/8 en sol menor; el tema, c. 3–18). Rápidos en 6/8 y en menor,
fuera de `particion.json`, ni el andamio (op. 68/8) ni los temas célebres. Montados con `montar_ancla2.py` en
`ancla/kits/p01–p06`, J2 en los dos órdenes, un subagente nuevo por juicio (12 juicios).

| Candidato | Schumann: o1 · o2 | Chaikovski: o1 · o2 | Juicios ganados | ¿Pierde con todos? |
|---|---|---|---|---|
| A | pierde · gana | pierde · pierde | 1 de 4 | no |
| B | gana · gana | pierde · pierde | **2 de 4** | no |
| C | pierde · gana | pierde · pierde | 1 de 4 | no |

Juicios descartados: ninguno (nadie identificó la obra: algunos nombran un estilo, «scherzo romántico, tipo
Mendelssohn o Schumann», sin identificarla). Lo que los jueces nombran a favor del real (Chaikovski, 6 de 6): la
melodía baja una octava por suspiros **sobre un pedal de tónica con voces interiores cromáticas**, el martilleo
de una nota mientras el bajo camina, la repetición que se desvía al final y la cima guardada para la semicadencia.
Contra los nuestros: «bajo de fundamentales, un acorde por compás», «solo se mueve la superficie». Lo que ganó B
frente a Schumann (2–0): la célula reconocible que insiste sobre otra armonía (c. 1 sobre i, c. 3 sobre V), la
secuencia que gana la cima Do6 por grados con el bajo subiendo a la vez y el período que cierra en la tónica.

## Comparaciones

| Par | `evaluador.py --frente-a` | Gana |
|---|---|---|
| B frente a A | Δ +0,05 (empate): bajo +0,41, forma −0,67 | B por el ancla (2 frente a 1) |
| B frente a C | Δ +0,93 (leve): bajo +1,50, textura +1,64 | B |

No hizo falta J2 entre hermanos: B gana el ancla solo.

## Elección

**B.** Gana 2 de 4 juicios frente a los reales (2–0 a Schumann) y empata o gana al evaluador. Cambios al plan: la
armonía de A1/A2 sigue el dúo de B (en F5: i | V65 i | V | i VI | i6 | iio65 | Cad64 V7 | V; tras F8: i | iv64 i | V | i VI | i6 | iiø65 | VI V | V), el canto de B es la cabeza de
B aumentada al triple (Mi♭–Re | Do–Re), y en A3 el bajo nuevo (P5) baja Sol–Fa | Mi♭–Do | Si♭–La | Sol–Mi♭ (al principio era Do♯–Re en c. 35; un juez de las particellas marcó 8.as con el canto).

**Lo que se lleva del ancla a F6–F7** (lo que los jueces premian en el real, sin copiar notas): en la exposición, una
voz interior del piano que se mueve (por cromatismo donde cabe) mientras el bajo se mece en Sol (c. 1–2), y la
repetición que se desvía al final; el piano no debe dar «un acorde por compás sobre la fundamental» (la textura de O1 se mueve en corcheas
dentro del acorde, con una línea interior).

## F6: particellas y clímax (`elegir-versiones.md` §7; juicios en `juicios.jsonl`)

**Particellas** (`candidatos/particellas.py`; melodía y bajo de las 42 c.). a: el mapa más simple (A2 = A1 en el
violín con la CAI; A′ = A2 literal con dos compases de cola sobre la tónica). b: el mapa del plan (A2 en el piano,
A′ con la melodía literal sobre un bajo nuevo, cadencia rota y rehecha con la 6.ª aumentada). J2 a ciegas
(`particellas/kit/o1`, `o2`): **b en los dos órdenes** (confianza 4 y 4): «cambia en cada regreso una sola capa, y
cada vez una distinta»; «el final devuelve y resuelve la armonía del clímax con la célula del tema». Un juez marcó
8.as Do♯–Re entre el canto y el bajo en c. 35: en F7 el bajo nuevo pasa por Si♭–La (7.ª disminuida en 4/2 → V64).
`particella.ly` = `particella-b.ly`.

**Clímax** (`candidatos/obra.py a|b|c` → `candidatos/climax-*.ly`; kit con los c. 21–36). a: el Do♯6 tenido sobre
la 6.ª alemana y el 6/4 con el giro en corcheas (la cima Mi♭6, una corchea). b: la célula Do♯–Re agitada y el Mi♭6
tenido sobre V (sin 6/4). J2 entre a y b: **1–1** (cada juez eligió la de la 2.ª posición: uno por la cima tenida
de b, el otro por la conducción alemana → 6/4 → V de a y las 5.as de b). En lugar de desempatar con el juez de audio
(no se puede usar en el examen), se escribió c, que junta la conducción de a y la línea de b, y se juzgó frente a
los dos: **c gana 4–0** (frente a a, 2–0; frente a b, 2–0). Después, en F8, el c. 31 cambió la escala por la idea del
tema una 8.ª arriba (aviso `[reexposición nueva]`).
