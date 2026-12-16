# Material temático: «Tras la tormenta»

> F5–F6. Motivo, línea de fondo, dúo, potencial, ancla y elección; al final, las particellas.
> Candidatos en `bocetos.ly` (A c. 1–16, B c. 17–32, C c. 33–48; pruebas de potencial c. 49–66).

## Motivo

- Ritmo: blanca con puntillo – corchea – corchea | negra con puntillo – corchea – blanca.
- Intervalos: una nota que se queda con su bordadura inferior (Sol–Fa–Sol) y su respuesta, salto de 5.ª abajo a
  contratiempo sobre una corchea breve y vuelta al centro (Fa5–Si♭4–Mi♭5): el salto del maestro, no el de manual.
- Carácter: el aire quieto después de la lluvia; respira en la nota larga.

## Línea de fondo y miembros

- Prolonga Sol5 (3̂) en c. 1–4, con la bordadura La♭5 como techo, que solo llega en c. 5–6.
- Ámbito de la primera frase: Si♭4–Sol5 (una 6.ª); se abre a La♭5 en c. 5.
- Miembros 2 + 2 | 4: presentación (célula y su eco una 3.ª abajo sobre el vi) y continuación que sube por grados
  Mi♭–Fa–Sol–La♭ a la cima del tema y baja a la semicadencia.
- a′ repite c. 1–5 en bloque; el cambio colocado es el La♮ del bajo en c. 14 (cadencia en Si♭).
- La cima de la obra (Do♭6) no está en el tema: llega en a″ (c. 30).

## Candidatos (cada uno, como dúo)

| # | Enfoque | Bajo (`tipo`, salida → meta) | ¿Se reconoce en 2 s? | Saltos: ¿de maestro? | Dúo | Descartado por |
|---|---|---|---|---|---|---|
| A | nota larga + bordadura; salto a contratiempo | mixto, Mi♭3 → Si♭2 (pedal corto, vi, ii65–V, Do♭ cromático) | sí (la nota que se queda) | sí, salvo el Si♭4→Mi♭5 sobre blanca (corregido en F7) | oblicuo en las notas largas, 10.as en c. 5 | — |
| B | notas repetidas + salto de 6.ª y relleno por grados | el mismo que A | sí (el ritmo) | el salto de 6.ª a la nota larga en cada miembro: de manual | paralelo en exceso | — (empata con A en el ancla) |
| C | giro en tresillo + salto de 4.ª | mixto, más quieto | menos | 4 de 6 saltos de manual | — | mel.salto |

## Potencial de desarrollo (aviso de riesgo, no filtro)

| # | Alturas distintas de la cabeza | Cambios de dirección | Fragmentación | Secuencia | Modo o registro | ¿Riesgo? |
|---|---|---|---|---|---|---|
| A | 4 (Sol, Fa, Si♭, Mi♭) | 3 | la bordadura sola sirve para la liquidación (RT) | por 3.as, natural | en do menor, invertida, sirve para b | no |
| B | 3 | 2 | el salto de 6.ª, rígido | sí | sí | límite |
| C | 5 | 4 | sí | sí | sí | no |

## Ancla (`eleg.ancla`)

Reales (16 c. cada uno, transportados por la herramienta): Händel, Sonata HWV 361, I (`handel-hwv361-1`, la mayor) y
Mozart K. 458, III (`ancla-mozart-k458-3`, mi♭ mayor). Lentos en 4/4, compás de 1 redonda, fuera de la partición de
prueba; `critico_g1.en_examen` → False en los dos (no se abrió `referencias.toml`). Kit montado con
`montar_ancla2.py` en el scratchpad; clave en `ancla-clave.json`, respuestas en `ancla-respuestas/`.

| Candidato | Händel: o1 · o2 | Mozart: o1 · o2 | Juicios ganados | ¿Pierde con todos? |
|---|---|---|---|---|
| A | gana · gana | pierde · pierde | 2 de 4 | no |
| B | gana · gana | pierde · pierde | 2 de 4 | no |

Ningún juez reconoció una obra (8 válidos). Contra Mozart, los jueces nombran a su favor el bajo como línea
(fa–fa♯–sol bajo la cima reservada re♭6, c. 10) y nuestra **cima gastada en el c. 3** (La♭5) con un bajo de
fundamentales. Contra Händel, nuestros candidatos ganan por la cima ganada por grados (c. 5) sobre el Do♭ del bajo
(c. 6) y por el desvío colocado del c. 14.

## Elección

A y B empatan (2–2). Se elige **A**: su cabeza tiene la nota que se queda y la bordadura (mejor potencial: la
liquidación de la RT y la inversión de b salen de ella), y B repite el mismo salto de 6.ª en cada miembro.
Lo que el ancla enseñó, aplicado: el eco del c. 3 baja una 3.ª (Mi♭5 sobre el vi) para que el La♭5 se gane en c. 5;
el bajo de a″ es una línea que sube a la cima (lección directa de Mozart).

Técnicas de desarrollo previstas: (1) inversión de la célula en b (bordadura superior, en el piano); (2) liquidación
de la cabeza en la RT (solo la bordadura, luego solo la nota larga); (3) rearmonización de la melodía de a sobre un
bajo que sube en a″.

## Particellas (F6, `proc.particellas`)

Dos mapas que difieren en a″ (c. 25–28): **a**, el violín repite el tema y el bajo sube por grados Mi♭2–Do3 hasta el
Do♭ del clímax; **b**, el tema pasa a la m.d. del piano con el bajo de a y el violín en contracanto. Kit anónimo con
`partitura_texto.py` (sin título), J2 en los dos órdenes; respuestas en `particella-respuestas/`.

| Par | J2 (A = a) | J2 (A = b) | Gana |
|---|---|---|---|
| a frente a b | a (conf. 4) | a (conf. 4) | **a**, 2–0 |

Los dos jueces nombran lo mismo: el bajo de a″ que convierte el regreso en la rampa al clímax; en b, el intercambio de
papeles repite lo que ya hizo la sección b y el bajo de c. 25–28 es el de c. 1–4. Queda **particella-a**.

Candidatos de clímax (`clim.caracter`): se compararon sobre el papel el de registro (Do♭6 sobre el ♭VI, c. 30) y uno
armónico (el viio7 de b repetido en a″, sin subida de registro); se queda el de registro, que el último clímax del
catálogo fue armónico y la particella ganadora ya lo prepara con el bajo. No se pidió juicio J2 aparte (fricción en
`notas.md`).
