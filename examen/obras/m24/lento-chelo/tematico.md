# Material temático: Lento cantabile en re menor

> F5. Motivo, línea de fondo, dúo, potencial y elección entre candidatos (`melodia-y-motivo.md` §10–§11,
> `dos-voces.md`, `elegir-versiones.md` §8). Candidatos en `candidatos/`, todos con 0 errores del analizador.

## Motivo (el del candidato elegido, B)

- Ritmo: negra con puntillo – negra – corchea (6/8), y la negra con puntillo ligada que se queda (c. 2, 4, 6).
- Intervalos: bordadura superior por semitono (La–Si♭–La) y caída por grados (Sol–Fa–Mi–Re): «el suspiro que se
  queda».
- Carácter: una voz que insiste en una nota y se deja caer; el balanceo del 6/8 sin arpegio.

## Línea de fondo y miembros

- Notas prolongadas en la primera frase: La4 (5̂, c. 1–2) → Re4 (1̂, c. 4): un 5–4–3–2–1 lento en 4 c.
- Ámbito de la primera frase: Re4–Si♭4 (6.ª menor); se abre a Do5 en el c. 5 (la cabeza un tono arriba, VI).
- Miembros: 4 + 4 (c. 1–4 llega a 1̂; c. 5–8 sube la cabeza a Si♭–Do–Si♭ y cae a la semicadencia, Mi–Do♯).
- Qué se repite: el consecuente (c. 9–16) repite c. 1–6 con el bajo y la armonía (`rep.inmediata`) y cambia la
  cadencia (c. 15–16: CAP en 1̂ en lugar de la semicadencia).
- La cima del tema: Do5 (c. 5 y 13). Se guarda Re5 para el clímax (c. 25, `clim.registro`).

## Candidatos (cada uno, como dúo)

| # | Enfoque | Bajo (`tipo`, salida → meta) | ¿Se reconoce en 2 s? | Saltos | Dúo en banda | Descartado por |
|---|---|---|---|---|---|---|
| A | La nota tenida que sube por grados (Fa–Sol, La–Si♭) con la respuesta en salto de 4.ª | grados, Re3 → La2 | sí (la 6.ª Mi–Do♯ de la semicadencia) | uno, de 4.ª, recuperado | sí | — (pasa el ancla con aviso; parecido nombrado una vez con la *Gondellied*) |
| B | La bordadura La–Si♭–La que se queda y cae por grados | grados, Re3 → Re2 (por Sol2–Fa2) | sí (la bordadura de semitono) | ninguno de manual | sí | — (**elegido**) |
| C | Nota repetida y salto de 6.ª ascendente con caída (Re Re–Si♭–La) | mixto, Re3 → La2 | sí (el salto de 6.ª) | el salto de 6.ª en cada frase: riesgo de `mel.salto` | sí | — |

## Potencial de desarrollo (`candidatos/lc-potencial-*.ly`)

| # | Alturas distintas en la cabeza | Cambios de dirección | Fragmentación | Secuencia | Otro modo / registro |
|---|---|---|---|---|---|
| A | 4 | 3 | bien (la nota que sube) | bien | correcto |
| B | 3 | 2 | **muy bien**: la bordadura sola sirve de célula (c. 2–3 del boceto) | bien (eslabones por grados, c. 5–8) | **muy bien**: en re mayor y en el grave, otra luz (c. 9–10) |
| C | 4 | 3 | regular (la nota repetida se vacía) | regular (el salto de 6.ª se agranda) | correcto |

## El ancla (`eleg.ancla`; `ancla/experimento.toml`, `ancla/experimento-t1b.toml`)

Reales: Schubert D 774 (6/8, la♭ menor, barcarola; c. 9–20 y 22–25) y Bach BWV 1031, II (6/8, sol menor,
siciliano; c. 1–16), del grupo `anclas-lento` en compuesto y menor. El par de BWV 1031 se quedó casi sin juicios
válidos (los jueces lo tomaron por la *Gondellied* op. 19 n.º 6, el andamio de F1, aunque no lo era): repetición
`t1b` con Schumann op. 68 n.º 11 (c. 1–8 y 17–24), el real lento en menor más cercano.

| Candidato | frente a D 774 | frente a BWV 1031 | frente a op. 68/11 | Juicios válidos ganados |
|---|---|---|---|---|
| A | 0 de 2 | 0 de 1 válido (1 descartado: nombra la *Gondellied* al hablar de A: **parecido**) | 1–1 (empate) | 1 de 4 |
| B | 0 de 2 | 1 de 1 válido (1 descartado: nombra la *Gondellied*) | — | **1 de 3** |
| C | 1–1 (empate) | sin válidos (2 descartados) | 0 de 2 | 1 de 4 |

- Descartados (`eleg.validez`, el juez nombra una obra concreta): t1 p01/o1, p01/o2, p02/o1, p05/o2.
- Ninguno pierde con todos los reales. **Elegido B, por la puntuación** (1 de 3 frente a 1 de 4).
- Lo que los jueces nombraron **a favor de los reales**: la cima reservada y ganada con la célula transformada sobre
  un bajo que sube; un bajo y un plan tonal que avanzan. **En contra de los nuestros**: el consecuente que copia 6 c.
  literales, la cima gastada pronto, un solo ritmo.
- El parecido de A con la *Gondellied* (el andamio): otra razón para no elegirlo. B no se tomó por ninguna obra.
- Los 16 juicios, en el registro con `--nivel tema` (kits `examen-m24/lento-chelo/ancla-t1/pNN` y
  `ancla-t1b/pNN`).

## Elección y tres técnicas de desarrollo

Elegido **B** (`candidatos/lc-tema-b.ly`). Lo que los jueces echaron de menos se resuelve en la forma, no puliendo
el tema: la cima Re5 se guarda para el clímax, el bajo del regreso cambia y la B trae otro ritmo.

1. **Fragmentación de la bordadura** (La–Si♭–La): en la retransición (c. 27–30) sobre el pedal de La, el violonchelo
   liquida la bordadura; y en la coda, la bordadura Fa–Fa♯–Sol en la voz interior (la promesa).
2. **Cambio de modo y de registro**: en la B (fa mayor), el piano toma la cabeza en el agudo y el violonchelo hace el
   contracanto en el grave (`forma.b-lento`).
3. **Secuencia por grados de la cabeza**: hacia el clímax (c. 23–25), la cabeza sube por eslabones hasta Re5.

## Matriz de contraste (por material)

| Material | A (3–18) | B (19–24) | Clímax (25–26) | RT (27–30) | A′ (31–38) | Coda (39–42) |
|---|---|---|---|---|---|---|
| Melodía | tema B en el violonchelo | tema nuevo en el piano; el violonchelo, contracanto | cabeza en secuencia, cima Re5 | bordadura liquidada | tema literal (c. 1–8) | cabeza en el violonchelo, grave |
| Bajo | grados (pedal y lamento) | grados, sube Fa–Do | saltos, Re–Si♭ | pedal La | otro bajo (cromático) | pedal Re |
| Figura del piano | corcheas con la nota que canta | acordes en corcheas, el tema en la m.d. | octavas, f | acordes tenidos | corcheas con voz interior cromática | acordes tenidos |

## F6: el panel (particellas, costura y clímax)

| Decisión | Kit | J2 o1 | J2 o2 | Desempate | Elegida |
|---|---|---|---|---|---|
| Particella (a frente a b) | `particellas/` | a (4) | a (3) | — | a |
| Costura del regreso (x frente a y) | `costura/` | y (2: «no sabe») | y (3) | juez de audio (`costura/audio/juez-audio.lote-resultados.json`): y 4 de 4, confianza 4–5 | y |
| Clímax (x frente a y) | `climax/` | y (3) | y (4) | — | y |

## F9: revisiones (compuerta, `--nivel pasaje`)

| Revisión | Kit | Resultado | Entra |
|---|---|---|---|
| r1, retardos en el tema (c. 4, 8, 12, 16, 32, 36) | `rev-r1/` | 3 de 3 (3, 3, 3) | sí |
| r2, clímax con la célula (c. 24–26) | `rev-r2/` | 1 de 3 (la v1 gana en los dos órdenes) | no |
| r3, contracanto del vc en la B (c. 19–24) | `rev-r3/` | 3 de 3 (4, 4, 4); lesión sin cima: 2 de 2 para la r3 (`lesion-r3/`) | sí |
