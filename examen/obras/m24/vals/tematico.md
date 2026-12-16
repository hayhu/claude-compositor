# Material temático: Vals en la menor «La carta»

> F5. Motivo, línea de fondo, dúo, potencial y elección entre candidatos. Candidatos en `candidatos/`
> (`cand.py` → `tema-a|b|c.ly`; `potencial.py` → `potencial-a|b|c.ly`), compilados sin audio.

## Motivo (el elegido, A)

- Ritmo: silencio en el 1 – negra – negra ligada al compás siguiente | negra – blanca (la nota que cruza la barra).
- Intervalos: Mi5–Fa5 | Fa5–Mi5: la 2.ª menor que se hace retardo sobre el bajo que cambia (4–3 sobre i6; 9–8 sobre
  iiø65 en la secuencia Re–Mi | Mi–Re).
- Carácter: una frase que se suspende en el aire y cae medio tono; la carta que duda.

## Línea de fondo y miembros

- Notas que se prolongan: Mi5 (c. 1–4, por el retardo Fa–Mi y el Re–Mi de la secuencia); La5 en la continuación;
  Mi5 en la semicadencia (nota abierta) y Do5 en la cadencia del consecuente (nota abierta).
- Ámbito de la primera frase: Re5–Fa5 (3.ª); se abre a La5 en el c. 5 y a Do6 en el c. 14.
- Miembros: 2 + 2 | 4 (oración); el consecuente repite los c. 1–4 y cambia la continuación hacia la cadencia.
- La cima Do6, guardada para el consecuente (c. 14), de paso; vuelve con el tema en A′ (c. 38).

## Candidatos (cada uno, como dúo)

| # | Enfoque | Bajo (`tipo`, salida → meta) | ¿Se reconoce en 2 s? | Saltos | Dúo en banda | Descartado por |
|---|---|---|---|---|---|---|
| A | retardo que cruza la barra; gira en torno a Mi5 | grados La–Do–Re–Re–Do–Si–Mi (sube, se queda, baja) | sí, por el ritmo silencio–negra–ligada | uno, Mi–La a contratiempo (c. 5) | oblicuo en c. 3–4 (el bajo se queda en Re) | — (elegido) |
| B | sube por grados hasta la meta, ritmo con puntillo | grados La–Si–Do–Re–Si–Mi | a medias: el puntillo es de manual | ninguno amplio | contrario en bloque (bajo y melodía suben juntos c. 1–4: 10.as) | — |
| C | nota repetida y salto de 8.ª a contratiempo que vuelve | pedal La (2 c.), Sol♯–Si–Do–Re–Mi | sí, por la nota repetida y el salto | 8.ª a contratiempo en c. 1 y 3 | pedal al empezar; luego grados | — |

Ninguno se descartó antes del ancla: los tres pasan `analizar.py` con 0 errores (avisos de acompañamiento esperables
en un candidato con el vals mínimo: `[bajo]` en rejilla, `[piano socio]`, `[piano sin voz interior]`). `[salto de
manual]` en A: 2 de 3 saltos (el Mi–La del c. 5 y el del c. 13 caen en una negra ligada, que cuenta como larga): se
vigila en la obra.

## Potencial de desarrollo (aviso de riesgo, no filtro)

| # | Alturas distintas de la cabeza (c. 1–2) | Cambios de dirección | Fragmentación (4 c.) | Secuencia (2 eslabones) | Modo o registro | ¿Riesgo? |
|---|---|---|---|---|---|---|
| A | 2 (Mi, Fa); 3 en c. 1–4 | 1 | buena: el retardo se acorta a un compás y acelera (sirve a la retransición) | buena (La–Si♭ sobre iv, Sol–La sobre III) | do mayor: funciona (B, coda) | límite: < 4 alturas, pero con cambio de dirección. El plan se compromete a cambiar una capa en cada regreso y a un B con material propio |
| B | 5 | 1 | pobre: se queda en trozos de escala | correcta, genérica | correcta | no |
| C | 4 | 1 | buena (la nota repetida insiste) | buena | buena | no |

Tres técnicas de desarrollo de A y su sitio: (1) **fragmentación** de la célula a un compás en la retransición
(c. 30–32), cada vez más grave; (2) **inversión del semitono** en B: Si–Do que sube (sensible–tónica de do mayor)
frente al Fa–Mi que baja, dentro de las corcheas; (3) **la célula en otro bajo** en A′ (retardo 7–6 sobre Sol, c. 34)
y en la coda sobre el pedal de La.

## Ancla (`eleg.ancla`, `elegir-versiones.md` §8)

Reales: **Pejačević, *Gondellied* op. 4** (`ancla-pejacevic-gondellied`, 3/4, mi menor, ♩ 112, c. 1–16) y **Mozart,
K. 421, III. Menuetto** (`mozart-k421-3`, 3/4, re menor, ♩ 132, c. 11–26): danzas en 3/4 y en menor, tempo a ±25 %
de 144; fuera de la prueba apartada, no son el andamio (Chopin op. 69/2), ni célebres de `temas.toml`, ni de los
ejemplos de J2. Montaje con `montar_ancla2.py` (`ancla/experimento.toml`), los dos lados en la menor y reducidos a
melodía, bajo y armonía. Kit en el scratchpad (`q7/kits/pNN/oN`), clave en `juicios/ancla/clave.json`.
Registro: kit `examen-m24/vals/ancla-t1`, `--nivel tema`.

| Candidato | Gondellied: o1 · o2 | K. 421/3: o1 · o2 | Juicios válidos ganados | ¿Pierde con todos? |
|---|---|---|---|---|
| A | A (3) · A (3) | *descartado* (nombra «Chopin op. 34/2» para el real) · real (4) | 2 de 3 (0,67) | no (gana al Gondellied en los dos órdenes; pierde con K. 421) |
| B | B (4) · real (3) | real (4) · real (4) | 1 de 4 (0,25) | no (empate con el Gondellied) |
| C | C (5) · C (3) | real (3) · real (4) | 2 de 4 (0,50) | no |

Lo que los jueces nombran a favor del real (K. 421/3, los cinco juicios): la melodía insiste en una nota repetida
mientras el bajo baja por semitonos hasta una 6.ª aumentada: «superficie quieta, estructura activa»; y una segunda
frase que se abre a otra tonalidad y queda en suspenso. Contra nuestros temas: «el bajo da la fundamental de cada
compás» con un acorde por compás. A favor de A frente al Gondellied: «el bajo es una línea con meta», la cima Do6
guardada, la repetición en bloque con un solo cambio.

## Elección

**A**, por la puntuación del ancla (0,67 frente a 0,50 y 0,25; ninguno pierde con todos los reales). No hace falta
J2 entre hermanos (no hay empate). Lección para la obra, de lo que pierde con K. 421: en el regreso (A′) el bajo deja
de dar la fundamental de cada compás y se hace línea bajo la célula que insiste (bajada por grados La–Sol–Fa–Mi y
subida cromática Re–Re♯–Mi–Fa hacia la 6.ª alemana); ya estaba en el plan y se mantiene.

## F6: decisiones del panel (J2 a ciegas, los dos órdenes; registro `examen-m24/vals/...`)

| Elección | Candidatos | Resultado | Elegido |
|---|---|---|---|
| Particella (`particella`) | a (mapa del andamio) · b (mapa del plan: cima ganada, A′ con bajo nuevo) | b 2–0 (conf. 4 y 4) | b → `particella.ly` |
| Costura del regreso (`costura`) | a (cabeza liquidada) · b (el violín baja tenido y el piano dice la cabeza) · c (silencio general) | b 2–0 frente a a; a–c 1–1 (empate) | b |
| Clímax (`climax`) | x (hemiolia en las dos manos, acordes tenidos) · y (corcheas bajo el Mi6) | x 2–0 | x |
| Compuerta r1 (`compuerta-r1`) | v1 · v2 (crítica 1) | v2 3–0 | v2 |
| Compuerta r2 (`compuerta-r2`) | v2 · v3 (crítica 2) | v3 3–0 | v3 = `vals.ly` |
