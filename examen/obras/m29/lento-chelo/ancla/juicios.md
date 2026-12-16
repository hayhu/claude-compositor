# Ancla del tema (eleg.ancla) · m29 lento-chelo

Juez J2 (`docs/investigacion/evaluador-banda/juez/instrucciones-J2.md`), un agente nuevo por kit y orden, sin
contexto. Montaje con `montar_ancla2.py` (melodía, bajo y armonía, el real transportado a re menor). Las claves están
en `clave.json` (tanda 1) y `clave-t2.json` (tanda 2); las respuestas, en `respuestas/t1/` y `respuestas/t2/`.
Juicio inválido: el juez nombra la obra real (no cuenta). No se anotan en `evaluacion/juicios.jsonl` (encargo del
examen: los juicios se guardan en la carpeta de la obra).

## Tanda 1 (semilla 20261216): tema-a, tema-b y tema-c frente a Schubert D 774 y Bach BWV 1031/2

| Kit | A | B | Gana | Conf. | Válido |
|---|---|---|---|---|---|
| p01/o1 | tema-c | bwv1031-2 | bwv1031-2 | 3 | sí |
| p01/o2 | bwv1031-2 | tema-c | bwv1031-2 | 4 | no (reconoce BWV 1031) |
| p02/o1 | tema-c | d774 | d774 | 3 | sí |
| p02/o2 | d774 | tema-c | d774 | – | sí |
| p03/o1 | tema-b | d774 | d774 | 3 | sí |
| p03/o2 | d774 | tema-b | d774 | 4 | sí |
| p04/o1 | tema-a | bwv1031-2 | bwv1031-2 | 4 | no (reconoce BWV 1031) |
| p04/o2 | bwv1031-2 | tema-a | bwv1031-2 | 4 | no (reconoce BWV 1031) |
| p05/o1 | tema-b | bwv1031-2 | bwv1031-2 | 4 | sí |
| p05/o2 | bwv1031-2 | tema-b | **tema-b** | 3 | sí |
| p06/o1 | tema-a | d774 | d774 | 3 | sí |
| p06/o2 | d774 | tema-a | d774 | 3 | sí |

Válidos: tema-a 0/2, tema-b 1/4, tema-c 0/3. BWV 1031 se reconoce en 3 de 6 juicios: ancla gastada; en la tanda 2
se cambia por Mendelssohn op. 30 n.º 6 (c. 6–21).

Lo que los jueces nombraron en contra de los tres candidatos (casi con las mismas palabras): consecuente que copia
6 compases (c. 9–14 = c. 1–6); cima Si♭4 gastada en el c. 5 por salto y repetida en el c. 13; el mismo gesto de
salto y relleno en casi todos los compases; bajo en fundamentales y círculo de quintas «de manual». A favor de los
reales: la nota meta que sube por grados, la cima guardada para el c. 13 sobre una armonía nueva, el bajo como línea
con meta hacia la cadencia.

## Tanda 2 (semilla 20261217): tema-d (revisión) frente a D 774 y Mendelssohn op. 30/6; tema-b frente a op. 30/6

| Kit | A | B | Gana | Conf. | Válido |
|---|---|---|---|---|---|
| p01/o1 | tema-b | mend306 | mend306 | 3 | sí |
| p01/o2 | mend306 | tema-b | mend306 | 4 | no (cree reconocer op. 19/6) |
| p02/o1 | tema-d | mend306 | **tema-d** | 3 | sí |
| p02/o2 | mend306 | tema-d | mend306 | 3 | no (cree reconocer op. 19/6) |
| p03/o1 | tema-d | d774 | **tema-d** | 3 | sí |
| p03/o2 | d774 | tema-d | d774 | 4 | sí |

## Puntuación del ancla (juicios válidos)

| Candidato | Gana / válidos | Pierde con todos los reales | Decisión |
|---|---|---|---|
| tema-a | 0 / 2 | sí | fuera |
| tema-b | 1 / 5 | no | queda |
| tema-c | 0 / 3 | sí | fuera |
| **tema-d** | **2 / 3** | no (gana a op. 30/6 y empata con D 774) | **elegido** |

En contra de tema-d (para la escritura, F7): «octavas y arpegios de entrada algo escolares (c. 1, 3, 5–6)», «las
mismas dos figuras rítmicas en casi todos los compases» (p02/o2, p02/o1). Se atiende en F7 sin tocar la línea:
ritmo propio del miembro de la continuación (c. 8) y el bajo con ritmo propio.
