# Temático: Allegro brillante en la mayor (F5)

## Línea de fondo y miembros
- Línea de fondo del estribillo: La–Sol♯–Fa♯ (las notas repetidas de los c. 1, 3 y 5), coronadas por el salto de
  8.ª; Si4 en la semicadencia (c. 8); en el consecuente, la cima Si5 guardada para el c. 14 y La4 en la CAP (c. 16).
- Miembros: 2 + 2 + 2 + 2 (la cabeza y su caída, emparejadas); el cuarto miembro (c. 7–8) rompe la secuencia con la
  escala que sube (mel.secuencia: el tercer eslabón, c. 5–6, aún igual; el corte llega en el c. 7).

## Candidatos (cada uno como dúo con una voz interior, `candidatos/tema-*.ly`, generados por `gen_tema.py`)

| Cand. | Enfoque (`melodia-y-motivo.md` §10) | Cabeza (c. 1–2): alturas distintas · cambios de dirección | Analizador |
|---|---|---|---|
| A | nota repetida con ritmo y salto de 8.ª a contratiempo que cae por grados; la cabeza baja un grado cada 2 c. | 8 · 3 | 0 errores; [ritmo], [bajo] rejilla, [piano socio], [piano sin voz interior] |
| B | cuerdas cruzadas: una línea que sube por grados bajo la nota que insiste (bariolaje Mi5, Fa♯5, La5) | 5 · 7 (zigzag) | 0 errores; [melodía] 3.as 33 % (el bariolaje), [bajo] rejilla |
| C | nota larga que se queda mientras el bajo se mueve y respuesta en cascada de semicorcheas | 6 · 3 | 0 errores; [melodía] 3.as 26 %, [piano socio] |

Ninguno se descartó en el paso 3 (ola por compás, salto de manual, arpegio sin oficio, cima gastada, dúo fuera de
banda). Riesgo anotado: en B, el 33 % de 3.as viene del bariolaje (la línea real va por grados).

## Prueba de potencial (`tema.potencial`, `candidatos/potencial-*.ly`)
- **A**: la fragmentación (la cabeza sola, por grados: La, Si, Do♯–Re, Mi–Mi6) acelera bien; la secuencia de 2
  eslabones (en IV y en V) funciona; en menor (la menor) la cabeza cambia de carácter sin perder el gesto. Sin riesgo.
- **B**: la secuencia es mecánica (el bariolaje se transporta sin cambiar: riesgo de escalera); en menor sirve.
- **C**: la cascada sola se fragmenta bien (dos cascadas por compás); la nota larga, en secuencia, da una línea
  ascendente Mi–Fa♯–Sol♯; en menor, muy natural.
Ningún candidato está en riesgo (todas las cabezas con ≥ 4 alturas y cambios de dirección).

## El ancla (`eleg.ancla`, `elegir-versiones.md` §8; `ancla/experimento.toml`, kit `examen-m24/rapido-brillante/ancla-t1`)

Reales: Mozart, Cuarteto K. 428, IV (rondó, 2/4, mi♭) y K. 458, IV (rondó, 2/4, si♭), del grupo `anclas-rapido`;
montados con `montar_ancla2.py` (melodía, bajo y armonía, transportados a la mayor, 16 c.). Búsqueda de etiquetas
en el kit: vacía (salvo «Armonía», que es el formato de la reducción, igual en los dos lados).

| Par | Orden 1 (gana, confianza) | Orden 2 (gana, confianza) | Resultado |
|---|---|---|---|
| A – K. 458 | K. 458 (3) | K. 458 (3) — **descartado**: el juez atribuye el real a una obra concreta de Haydn (`eleg.validez`) | A pierde (1 válido) |
| A – K. 428 | A (3) | A (3) | A gana en los dos órdenes |
| B – K. 458 | K. 458 (3) | K. 458 (3) | B pierde |
| B – K. 428 | B (3) | B (3) | B gana en los dos órdenes |
| C – K. 458 | K. 458 (4) | K. 458 (3) | C pierde |
| C – K. 428 | C (4) | C (4) | C gana en los dos órdenes |

Puntuación (juicios ganados / válidos): **A 2/3 (0,67)**, B 2/4 (0,50), C 2/4 (0,50). Ninguno pierde con todos los
reales. Ningún candidato fue tomado por una obra concreta.

Lo que los jueces nombran: del K. 458, «una célula que se canta sola, que insiste y guarda el registro alto y el tutti
para la segunda vuelta»; contra A, «el mismo arco de estudio (notas repetidas + salto + caída) en c. 1, 3, 5» y «la
cima La5 gastada en el c. 1»; a favor de A frente al K. 428, «el bajo es una línea con inversiones y sube Re–Re♯–Mi
hasta el 6/4, donde la melodía estrena la cima Si5 reservada».

## Elección
**A**, por la puntuación del ancla (`elegir-versiones.md` §8, paso 5: entre los que quedan, decide la puntuación; J2
entre hermanos y el potencial solo desempatan). El tercer eslabón de la secuencia (c. 5) y la escala de relleno (c. 7)
quedan anotados como el riesgo que los jueces nombran; la obra lo compensa cambiando una capa en cada regreso
(`rep.regreso`) y dando a la copla otro pie.

### De dónde sale cada tema (`composicion-global.md` §1)
| Material | Célula | Transformación |
|---|---|---|
| a (estribillo) | La La La – La5 Sol♯ Fa♯ | — |
| b (copla, mi mayor) | la nota repetida y la caída por grados | aumentación (la nota repetida se vuelve blanca ligada) e inversión (la caída, corcheas ligadas que suben) |
| RT | la cabeza (tres notas picadas + salto) | fragmentación y cambio de modo (mi menor → mayor) |
| coda (clímax) | la cabeza | transporte al IV y a la cima (Re6), con la capa de semicorcheas |

### Tres técnicas de desarrollo y su sitio
1. **Fragmentación** de la cabeza (las tres notas picadas y el salto, cada vez más cortos): RT, c. 27–32.
2. **Cambio de modo**: la cabeza en mi menor (v, el Sol♮ de la promesa) y luego en mayor: RT, c. 27–30.
3. **Transporte y registro**: la cabeza en el IV, en la cima Re6, tras el silencio general: coda, c. 45.
