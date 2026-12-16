# Material temático: Andante cantabile en mi♭

> F5. Motivo, línea de fondo, dúo, potencial y elección entre candidatos (`melodia-y-motivo.md` §10–§11,
> `dos-voces.md`, `elegir-versiones.md` §8). Candidatos en `candidatos/`, todos con 0 errores del analizador.

## Motivo (el del candidato elegido, B)

- Ritmo: negra – dos corcheas – blanca (el «suspiro» que sube), y la respuesta negra con puntillo – corchea – blanca
  que baja.
- Intervalos: subida por grados de 4.ª (Si♭4–Do–Re–Mi♭5) hasta la blanca; respuesta Fa–Mi♭–Re.
- Carácter: una frase que respira y no termina de cerrar (el recurso: c. 8 en 3̂, c. 16 en el 3.º de la dominante).

## Línea de fondo y miembros

- Notas prolongadas: Mi♭5 (c. 1) → Re5 (c. 2) → La♭5 (c. 3) → Do6–Si♭5 (c. 4); el segundo miembro, Mi♭5 → Fa5 →
  Re5 → Sol5 (3̂, c. 8).
- Ámbito de la primera frase: Si♭4–Do6; la cima Do6 llega en el c. 4 (en el tema); se guarda Re♭6 para el clímax.
- Miembros: 4 + 4 (c. 1–4, a la dominante; c. 5–8, por el V42/IV y el iv prestado, a la CAI en 3̂).
- Repetición: a′ (c. 9–16) repite c. 1–6 con su bajo y su armonía y cambia la cadencia (c. 15: el La♮ de V7/V,
  semicadencia en Re5, el 3.º de la dominante).

## Candidatos (cada uno, como dúo)

| # | Enfoque | Bajo (`tipo`, salida → meta) | ¿Se reconoce en 2 s? | Saltos | Dúo en banda | Descartado por |
|---|---|---|---|---|---|---|
| A | La nota larga (Sol5) que se queda y un giro de corcheas que la rodea | grados, Mi♭3 → Si♭2 | sí | ninguno | sí | — |
| B | El suspiro que sube por grados a la blanca y cae | grados (décimas con el canto), Mi♭3 → Si♭2 | sí | ninguno | sí | — (**elegido**) |
| C | Nota repetida con puntillo (Si♭ Si♭. Si♭) y caída de 3.ª | grados y pedal, Mi♭3 → Si♭2 | sí | ninguno | sí, pero la superficie es la misma en 12 de 16 c. | — |

## Potencial de desarrollo (`candidatos/lv-potencial-*.ly`)

| # | Alturas distintas en la cabeza | Cambios de dirección | Fragmentación | Secuencia | Otro modo / registro |
|---|---|---|---|---|---|
| A | 4 | 2 | bien (el giro de corcheas solo) | bien | bien (sol♭ y el grave) |
| B | 4 | 1 | bien (la subida de corcheas, c. 3 del boceto) | **muy bien** (la subida admite eslabones por grados) | **muy bien**: en la cuerda Sol, en menor (c. 9–10) |
| C | 1 | 1 | pobre (la nota repetida se vacía) | regular | regular |

## El ancla (`eleg.ancla`; `ancla/experimento.toml`, `ancla/experimento-t1b.toml`)

Reales: Mozart, K. 458, III (Adagio, mi♭ mayor, 4/4; c. 1–16) y Haydn, op. 76 n.º 5, II (Largo cantabile e mesto,
fa♯ mayor, 2/2, transportado a mi♭; c. 1–16), los dos lentos cantabile de cámara en mayor con compás de redonda
del grupo `anclas-lento` (los demás están en 3/4 o 6/8). Ninguno es el andamio (Dvořák op. 75/1).

| Candidato | frente a K. 458 | frente a op. 76/5 | Juicios válidos ganados |
|---|---|---|---|
| A | 0 de 2 | 2 de 2 | 2 de 4 |
| B | 0 de 1 válido (t1 p02/o1 y p02/o2 nombran el «Nocturno op. 32 n.º 1» de Chopin; t1b o1 nombra la K. 457 de Mozart: descartados) | 2 de 2 | **2 de 3** |
| C | 0 de 2 | 2 de 2 | 2 de 4 |

- El par B–K. 458 se quedó sin juicios válidos en `t1`: se repitió (`t1b`, otra semilla y otros jueces) con el
  mismo real, porque el grupo no tiene otro real lento, mayor y en 4/4. Uno de los dos volvió a nombrar una obra.
- Nota: el registro marca como «atribuye una obra» t1 p02/o1 y t1b o1; t1 p02/o2 dice «quizá el op. 32 n.º 1, sin
  poder confirmarlo» y no lo marca. Se descarta por la regla (`eleg.validez`: nombra una obra concreta, acierte o
  no). Si se contara, los tres candidatos empatarían a 2 de 4 y B seguiría en cabeza por el potencial.
- Ninguno pierde con todos los reales (los tres ganan a Haydn en los dos órdenes; los tres pierden con Mozart).
  **Elegido B, por la puntuación.**
- Lo que los jueces nombraron **a favor de K. 458**: la cima reservada (re♭6) y preparada por un bajo que sube por
  semitonos; la célula que vuelve una 8.ª arriba, transformada; el bajo cromático con meta en la segunda mitad.
  **En contra de B**: la cima Do6 gastada en el c. 4 y repetida en el c. 12; la copia literal de c. 1–6 en c. 9–14;
  dos ritmos de compás. **A favor de B frente a Haydn**: el bajo en línea (décimas con el canto), los colores (Re♭,
  Do♭, La♮) que forman parte de la línea, la superficie quieta.
- Los 14 juicios, en el registro con `--nivel tema` (kits `examen-m24/lento-violin/ancla-t1/pNN` y `ancla-t1b/p01`).

## Elección y tres técnicas de desarrollo

Elegido **B** (`candidatos/lv-tema-b.ly`). Lo que los jueces echaron en falta va a la forma: la cima Re♭6 se guarda
para el clímax de la b (`clim.registro`), y el regreso a″ lleva el bajo cromático con meta.

1. **Secuencia de la subida** (Si♭–Do–Re–Mi♭): en la b, en do menor, por eslabones hasta Re♭6 sobre la napolitana.
2. **Cambio de portador y de registro**: en la b la m.d. canta la cabeza, el violín baja a la cuerda Sol con la
   subida de corcheas como contracanto (`forma.b-lento`, `piano.portador`).
3. **Fragmentación**: en la retransición, la subida de corcheas sola sobre el pedal de Si♭; en la coda, el suspiro
   en el grave y el Do♭–Si♭ en la voz interior.

## Matriz de contraste (por material)

| Material | a (1–8) | a′ (9–16) | b (17–22) | RT (23–24) | a″ (25–32) | Coda (33–34) |
|---|---|---|---|---|---|---|
| Melodía | tema en el violín | igual; cadencia a V | cabeza en la m.d.; el violín, contracanto en la cuerda Sol | subida fragmentada | tema literal hasta c. 30; cadencia en 1̂ | el suspiro, grave |
| Bajo | grados (décimas) | igual | mixto: nota común y bordadura Si♮; baja a la N6 | pedal Si♭ | cromático, baja por semitonos | pedal Mi♭ |
| Figura del piano | corcheas en la m.d. con voz interior que se mueve en la nota larga | la misma, una 8.ª arriba | acordes en corcheas con el tema arriba | acordes tenidos | corcheas con la voz interior cromática | acordes tenidos |

## F6: el panel (particellas, costura y clímax)

| Decisión | Kit | J2 o1 | J2 o2 | Elegida |
|---|---|---|---|---|
| Particella (a frente a b) | `particellas/` | a (4) | a (4) | a |
| Costura (x frente a y) | `costura/` | y (3) | y (3) | y |
| Clímax (x frente a y) | `climax/` | y (3) | y (3) | y |

## F9: revisiones (compuerta, `--nivel pasaje`)

| Revisión | Kit | Resultado | Entra |
|---|---|---|---|
| r1, textura de a′ (c. 9–14: m.i. en corcheas quebradas) | `rev-r1/` | 3 de 3 (3, 3, 3) | sí |
| r2, giro La♭5–Do5–Fa5 en el tema (c. 6, 14, 30) y síncopa en el c. 18 | `rev-r2/` | 0 de 3 | no |
| r3, la m.d. contesta en las blancas de a′ (c. 9–14) | `rev-r3/` | 2 de 3 (o2 y o3, confianza 3, órdenes distintos) | sí |
