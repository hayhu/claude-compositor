# Temático (F5) · «Mar en calma» (m29, lento-violin)

## Motivo y línea de fondo

- **Célula de la nota que se queda**: Sol4 tenido dos tiempos y medio y una subida de tres corcheas por grados
  (La♭–Si♭–Do) que cruza la barra ligada (P3: «alguna nota cruza la barra»); responde una bajada en negras
  (Do–Si♭–La♭–Fa).
- **Línea de fondo**: 3̂ (Sol4) prolongado en a y a′; cima del tema Sol5 de paso (c. 6); en b, subida por grados
  Do5 → Do6 (c. 19–21); el 2̂–1̂ (Fa4–Mi♭4) se guarda para el final (c. 33–34).
- **Promesa**: Do♭ (♭6̂), ver `plan.toml` ([concepto] promesa).

## La oración (P3)

| c. | función | qué hace |
|---|---|---|
| 1–2 | idea básica (presentación) | célula (nota que se queda + subida que cruza la barra) y bajada en negras |
| 3–4 | idea básica repetida (en la dominante) | la célula una 2.ª arriba, sobre V7; bajada más corta (2 + 2 desiguales: la respuesta acaba en blanca) |
| 5–6 | continuación | fragmenta: miembros de 2 negras que suben por saltos de 3.ª (Do–Si♭–Re–Fa), ritmo que acelera a corcheas; Fa5 cruza la barra; cima Sol5 de paso |
| 7–8 | cadencial | bajada en corcheas a La♭4–Sol4; **cadencia rota** (CR a vi) en a; en a′, CAI |

Miembros desiguales (2 + 2 + 1½ + 2½: el c. 6 se encabalga con el 7 por la ligadura Fa5); la cadencia evitada
cabe en el 8 + 8 + 8 + 8 del encargo: en a″ la cadencia del c. 32 se evita (I6) y la frase lo intenta otra vez
(«one more time», c. 32–34), con lo que a″ tiene 10 compases (34 en total, dentro de los 32–36 del encargo).

## Candidatos y ancla del tema (`eleg.ancla`)

Tres candidatos (`candidatos/tema-a.ly`, `tema-b.ly`, `tema-c.ly`, 16 c. = a + a′, con acompañamiento mínimo):

| candidato | idea | analizador | |
|---|---|---|---|
| A | salto de 6.ª y relleno (Sol4 → Mi♭5 → Do5) | 0 errores; 8.as con el piano en c. 5, roce largo en c. 6 | ancla |
| B | ritmo con puntillo girando sobre Si♭4 | 0 errores; aviso `[ritmo]`; una ola por compás, bloques de 1 c. | descartado antes del ancla |
| C | línea que sube por grados desde la nota tenida | 0 errores | ancla |

Potencial (`candidatos/potencial-a.ly`, 8 c.): la cabeza fragmentada (c. 1–4), secuencia de dos eslabones
(do menor → fa menor, c. 5–6), la cabeza en mi♭ menor (c. 7–8). La célula aguanta la secuencia y el modo menor.

Ancla (J2 a ciegas, reducción a melodía, bajo y armonía con `montar_ancla2.py`; reales: Mozart K. 458/III y
Haydn op. 76/5/II, primeros 16 c.; `ancla/experimento.toml`, respuestas en `ancla/respuestas/`, clave en
`ancla/clave.json`, registro local en `juicios.jsonl`, no en `evaluacion/`):

| par | orden | gana | conf. | válido |
|---|---|---|---|---|
| C – K. 458 | o1 | K. 458 | 4 | sí |
| K. 458 – C | o2 | K. 458 | 4 | **no** (atribuye un nombre: «K. 282?») |
| C – op. 76/5 | o1 | **C** | 3 | sí |
| op. 76/5 – C | o2 | op. 76/5 | 3 | sí |
| A – op. 76/5 | o1 | op. 76/5 | 3 | sí |
| op. 76/5 – A | o2 | op. 76/5 | 3 | sí |
| A – K. 458 | o1 | K. 458 | 4 | **no** (atribuye un nombre: «K. 457?») |
| K. 458 – A | o2 | **A** | 3 | sí |

A: 1 de 3 juicios válidos; C: 1 de 3. Ninguno pierde con todos los reales: **pasa con aviso** (los dos).

Lo que critican los jueces: que a′ repita a′ literal en la reducción (es la `rep.inmediata` del encargo: la
reducción quita el cambio de textura), el salto-y-relleno de A (gesto de manual) y un dúo por bloques. De los
reales elogian una célula que vuelve una 8.ª más alta, una cima reservada sobre un bajo cromático y un tema que
promete más.

## Elección

Empate (1 de 3 válidos cada uno). Elijo **un tema que une la cabeza de C y la continuación de A**: la cabeza de C
(la nota que se queda y la subida por grados que cruza la barra, la que ganó a Haydn) da la célula que necesita
b (la subida que se alarga hasta el clímax); la continuación de A (c. 5–7: saltos de 3.ª que suben y bajada en
corcheas) da la fragmentación y la aceleración de P3, que en C eran negras uniformes. El híbrido no pasó por el
ancla como tal: lo cubre la particella (F6), que se juzgó entera con J2 (ver abajo). Las críticas se atienden en
el diseño: la cima se reserva (Sol5 de paso en el tema, Do6 solo en el clímax, sobre el bajo cromático de b:
Do3–Do♭2–Si♭1), y la vuelta en a″ va sobre otro bajo (P5).

## Tres técnicas de desarrollo

1. **La célula en do menor** (b, c. 17–18), en el piano: con Si♮, la «nota que se queda» como recuerdo.
2. **La subida alargada** (b, c. 19–21): las tres corcheas de la célula se hacen una subida por grados de una 6.ª
   (Do5–La5–Si♭5), con el Do♭ en el bajo, hasta el 6/4.
3. **Liquidación** sobre la pedal (c. 22–24): solo las bajadas en negras, cada vez más bajas, hasta el Sol4 del
   regreso; y en a″ la subida de la célula llega al **Do♭5** (c. 32), la promesa en el canto.

## Particellas (F6, `eleg.particella`)

Dos mapas de la obra entera (dúo melodía–bajo), juzgados por J2 en los dos órdenes
(`particellas-j2/`, clave en `particellas-j2/clave.json`):

- **particella-a** (`particella-a.ly`, 34 c.): a″ con el dúo nuevo (P5: bajo que sube Mi♭2–Fa–La♭–Si♭–Re–Mi♭ y
  baja por grados) y la extensión con cadencia evitada y el Do♭ en el canto.
- **particella-b** (`particella-b.ly`, 32 c.): a″ con el bajo de a y cadencia directa.

| orden | gana | conf. | por qué (resumen del juez) |
|---|---|---|---|
| o1 (A = a, B = b) | **a** | 4 | en a el bajo cambia y el final se ensancha con la coda en menor; b es *da capo* literal y cadencia apresurada |
| o2 (A = b, B = a) | **a** | 4 | «el tema vuelve igual sobre un bajo nuevo que tiene dirección, con un final evitado y oscurecido» |

Gana **a** en los dos órdenes: `particella.ly` = `particella-a.ly`.
