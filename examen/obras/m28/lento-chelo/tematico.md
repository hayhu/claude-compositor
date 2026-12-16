# Material temático: Romanza «El eco que responde distinto»

> F5–F6. Candidatos en `candidatos/` (compilados con `--sin-audio`), particellas en `particella-a.ly` y
> `particella-b.ly`. Juicios: `juicios-locales.md` (el registro común `evaluacion/juicios.jsonl` está fuera del
> alcance de esta prueba del examen: ver `notas.md`, fricciones).

## Motivo (el elegido, candidato C)

- Ritmo: negra – corchea – negra – corchea | negra con puntillo – negra con puntillo.
- Intervalos: una nota repetida (La3, 5̂) y un salto de 6.ª ascendente a contratiempo, a una corchea (La3→Fa4), que
  vuelve por grados en el compás siguiente (Mi4–Re4).
- Carácter: una voz que insiste en voz baja y de pronto se levanta, y vuelve: pregunta y suspiro.

## Línea de fondo y miembros

- Notas que se prolongan: La3 (repetida), y la nota del salto, que sube frase a frase: Fa4 (c. 2), Sol4 (c. 4), La4
  (c. 6); la cima, Si♭4, con la apoyatura cromática Sol♯–La (c. 7), la firma y la promesa.
- Ámbito de la primera frase: La3–Sol4 (7.ª); el tema completo, La3–Si♭4 (9.ª). Estrecho: es un tema de tenor.
- Miembros: 2 + 2 | 2 + 2 (antecedente, a la semicadencia en Do♯4) y 2 + 2 | 2 + 2 (consecuente, a la CAI en Fa4).
- Qué se repite y qué cambia: el consecuente repite el antecedente con su bajo y su armonía; el cambio colocado es el
  bajo de c. 14–15 (fa–re en lugar de re–fa) y la cadencia (Sol–Fa–Mi → Fa, 3̂, en lugar de la semicadencia). En la
  obra, además, cambia la textura de la m.d. (el eco a dos voces), como pide `rep.inmediata`.
- La cima: Si♭4 (c. 7 y 15), de paso, dentro de la bordadura cromática; la cima nueva, Re5, se guarda para el clímax
  (c. 35).

## De dónde sale cada tema (composicion-global.md §1)

| Material | Transformación de la célula | Dónde |
|---|---|---|
| Tema A | la célula, la nota del salto sube por frases | c. 2–17, 29–33 |
| El eco (m.d. en A) | la nota repetida con el salto cerrado (3.ª) o hacia abajo (inversión) | c. 3, 5, 9, 11, 13, 17 |
| Tema de B (piano) | inversión en modo mayor: La5 repetido que cae una 6.ª a Do5; la cima con apoyatura cromática Do♯–Re | c. 18–25 |
| Eco del vc en B | la célula en su dirección original (sube), contra la del piano, que baja | c. 19, 23 |
| Retransición | la cabeza sola, dos eslabones (el salto cae en Fa y en Sol♯) y el tercero roto | c. 26–28 |
| Subida al clímax | la bordadura Sol♯–La–Si♭ del tema, continuada Do–Do♯–Re | c. 34–35 |
| Coda | cabeza y cola del tema; el eco con Sol♮; la cabeza en el piano | c. 39–43 |

## Candidatos (cada uno, como dúo; 16 c.)

| # | Enfoque | Bajo (`tipo`, salida → meta) | ¿Se reconoce en 2 s? | Saltos: ¿de maestro? | Dúo en banda | Descartado por |
|---|---|---|---|---|---|---|
| A | sube 5–1–2 y se queda en 3̂; el eco en las notas largas | mixto re2 → re2 (3.as y lamento) | ritmo negra con puntillo–negra–corchea: poco propio | 4.ª a la negra del 2.º pulso, en cada frase: entre maestro y manual | sí | el ancla (pierde el único juicio válido) |
| B | nota que gira (bordaduras Fa–Mi–Fa, Sol–Fa♯–Sol, La–Sol♯–La) | grados | sí | sin saltos | sí | `mel.secuencia`: tres eslabones iguales que suben (escalera) y la bordadura de manual |
| C | nota repetida y salto de 6.ª a contratiempo, a nota breve, que vuelve por grados | grados re2 → re2 (lamento re–do–si♭–sol–la) | sí, por el ritmo de la nota repetida | sí: amplio, a contratiempo, a corchea, desde nota repetida, de vuelta al centro (`mel.salto`) | sí | — |

## Potencial de desarrollo (aviso de riesgo, no filtro; `candidatos/potencial-a.ly`, `potencial-c.ly`)

| # | Alturas distintas de la cabeza (c. 1–2) | Cambios de dirección | Fragmentación (4 c.) | Secuencia (2 eslabones) | Modo o registro | ¿Riesgo? |
|---|---|---|---|---|---|---|
| A | 4 (La, Re, Mi, Fa) | 1 | la cola Re–Mi–Fa sola sube bien a La4 | Do–Fa–Sol / Re–Sol–La: correcta, sin carácter | Re mayor grave: pierde el color | no |
| C | 4 (La, Fa, Mi, Re) | 1 | la nota repetida con el salto acortado (c. 3 de la prueba) se vuelve agitación: sirve para la retransición | Si♭ y Do repetidos con su 6.ª: el salto sigue siendo el nombre | Fa♯ repetido en Re mayor: el tema se vuelve luminoso | no |

## Ancla (`eleg.ancla`; `elegir-versiones.md` §8)

Montaje: `docs/investigacion/ancla-tema/montar_ancla2.py` con `ancla-experimento.toml` (clave en
`ancla-clave.json`; los kits, en carpetas anónimas `pNN/oN` fuera del repositorio). Reales lentos, 6/8 y menores del
grupo `anclas-lento` (los únicos de su compás y modo): **Schubert, D 774** (c. 9–24, la voz como melodía) y **Bach,
BWV 1031, II** (c. 1–16). Ninguno es el andamio (Mendelssohn op. 19 n.º 6); los dos se transportaron a re menor. Se
compararon los dos candidatos que pasaron el filtro (A y C). J2 (instrucciones-J2), un subagente nuevo por juicio.

| Candidato | D 774: orden 1 · orden 2 | BWV 1031: orden 1 · orden 2 | Juicios válidos ganados | ¿Pierde con todos? |
|---|---|---|---|---|
| A | pierde (4) · pierde (4) *descartado: «recuerda a una Gondellied de Mendelssohn»* | pierde (4) *descartado: nombra BWV 1031* · pierde (4) *descartado: toma el Bach por la Sicilienne de Fauré* | 0 de 1 | sí (el único par con juicio válido lo pierde; el par con Bach se queda sin juicios válidos) |
| C | **gana** (3) · **gana** (3) | pierde (3) · pierde (3) | 2 de 4 | no |

Lo que los jueces nombran a favor de los reales y contra los candidatos:
- contra A: un acorde por compás en la fundamental; tres semicadencias iguales en Mi4; c. 9–12 copia de c. 1–4; ámbito
  de una 8.ª; «correcto pero no promete música»;
- contra C (frente a Bach): el bloque de 4 c. suena 4 veces sin crecer, la misma cima Si♭4 en c. 6 y 14, ámbito grave
  y estrecho, nada diatónico fuera del Sol♯ y el Do♯; a favor de C: «la superficie está quieta y el bajo es una línea»
  (lamento en 10.as con el canto), la cima ganada por la octava y el cromatismo Sol♯–La–Si♭;
- a favor de Bach: la nota del salto que sube compás a compás, pedales con disonancia y la modulación a la relativa
  dentro del tema.

**Lo que se toma de ahí** (sin copiar notas): la nota del salto ya sube frase a frase en C (Fa, Sol, La); en la obra el
consecuente repetido lleva otra textura en la m.d. (el eco a dos voces), y la cima Si♭4 no vuelve una tercera vez: en
A′ la línea la supera por cromatismo hasta Re5.

## Elección

- Tema elegido: **C**.
- Por qué: es el único que no pierde con todos los reales (2 de 4 juicios válidos; gana a Schubert en los dos
  órdenes). A pierde su único juicio válido y B se descartó por escalera. No hizo falta J2 entre hermanos.
- Tres técnicas de desarrollo y dónde (`melodia-y-motivo.md` §8): **inversión** (el tema de B, en el piano: la 6.ª
  hacia abajo, c. 18–25); **fragmentación y secuencia** (la cabeza sola en dos eslabones en la retransición, c. 26–28);
  **extensión de la bordadura cromática** (Sol♯–La–Si♭ continuada a Do–Do♯–Re, la subida al clímax, c. 34–35).
- Riesgo por potencial: no. Aun así, cada regreso cambia una capa debajo (A′: bajo y textura).

## Particellas (F6, `elegir-versiones.md` §7)

Mismo material y mismo dúo salvo **qué capa cambia debajo del regreso** (una sola clase de cambio, para que J2
decida bien):

| Particella | Mapa de repetición | Asimetrías | Qué capa cambia en el regreso | Densidad |
|---|---|---|---|---|
| a | A (8 + 8, el consecuente repite 4 c. del antecedente) · B 4 + 4 · RT 3 · A′ (5 c. literales + extensión) · coda 5 | RT 3; A′ 10 (8 + 2); coda 5 | el bajo: re–sol–fa–mi–la (ii°6–i6–ii°7–V7) bajo los c. 29–32; fa–re–si♭–la hacia el clímax | el bloque de 4 c. del tema, 3 veces en 32 c. con un bajo distinto la tercera |
| b | igual | igual | ninguna en el dúo: el bajo de A calcado (re–do–si♭–sol–la; re–fa) bajo los c. 29–34 | el bloque, 3 veces igual |

| Par | J2 orden 1 (a = A) | J2 orden 2 (a = B) | Gana |
|---|---|---|---|
| a frente a b | a (3): «la reprisa se reconoce y a la vez empuja hacia el clímax» | a (3): «renueva la capa de abajo bajo la misma melodía y lleva a la cima en movimiento contrario» | **a**, en los dos órdenes |

- Elegida: **a** (pasa a `plan.toml`, campo `cambia` de A′). El evaluador no vota (difieren en el bajo del regreso:
  `eleg.panel`).

## Clímax (F6, v3; `clim.caracter`)

No se hicieron 2–3 candidatos de clímax con J2: la particella fija el dúo del clímax (Re5 del vc sobre Si♭ en 8.as,
Al6 → Cad64 → V) y la textura se decidió por regla: la m.i. sigue meciendo en corcheas (la figura del carácter), el
piano toma el Sol♯ de la Al6 en la voz superior y lo resuelve a La en el 6/4. Ver fricciones en `notas.md`.
