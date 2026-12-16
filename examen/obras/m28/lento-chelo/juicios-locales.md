# Juicios de esta obra (registro local)

> `eleg.registro` pide anotar cada juicio en `evaluacion/juicios.jsonl` con `herramientas.juicios anotar`. En esta
> prueba del examen no se puede tocar `evaluacion/`, así que los juicios quedan aquí, con los mismos campos. Las
> respuestas completas de los jueces se escribieron en carpetas temporales fuera del repositorio.

| Kit | Juez | Nivel | Orden | A | B | Mejor | Confianza | Validez |
|---|---|---|---|---|---|---|---|---|
| ancla p01/o1 | J2 (claude-opus-5-5) | tema | 1 | m28@tema-c | real:ancla-schubert-d774 | A (m28@tema-c) | 3 | válido |
| ancla p01/o2 | J2 | tema | 2 | real:ancla-schubert-d774 | m28@tema-c | B (m28@tema-c) | 3 | válido |
| ancla p02/o1 | J2 | tema | 1 | m28@tema-c | real:ancla-bach-bwv1031-2 | B (real) | 3 | válido |
| ancla p02/o2 | J2 | tema | 2 | real:ancla-bach-bwv1031-2 | m28@tema-c | A (real) | 3 | válido |
| ancla p03/o1 | J2 | tema | 1 | m28@tema-a | real:ancla-bach-bwv1031-2 | B (real) | 4 | descartado: nombra BWV 1031 (acierta) |
| ancla p03/o2 | J2 | tema | 2 | real:ancla-bach-bwv1031-2 | m28@tema-a | A (real) | 4 | fuera con --estricto: toma el real por la *Sicilienne* de Fauré |
| ancla p04/o1 | J2 | tema | 1 | m28@tema-a | real:ancla-schubert-d774 | B (real) | 4 | válido |
| ancla p04/o2 | J2 | tema | 2 | real:ancla-schubert-d774 | m28@tema-a | A (real) | 4 | descartado: «recuerda a una Gondellied de Mendelssohn» |
| particella p01/o1 | J2 | particella | 1 | m28@particella-a | m28@particella-b | A (particella-a) | 3 | válido |
| particella p01/o2 | J2 | particella | 2 | m28@particella-b | m28@particella-a | B (particella-a) | 3 | válido |

Clave del ancla: `ancla-clave.json`. Clave de las particellas: p01/o1 A = a, B = b; p01/o2 A = b, B = a.
