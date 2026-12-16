# Material temático (F5) — «Allegro brillante», m29

Tres candidatos del estribillo (16 c., 8 + 8), todos con el mismo bajo y la misma voz interior, para que el ancla
juzgue el tema y no el acompañamiento: `candidatos/rb29-tema-{a,b,c}.ly` (generados por `candidatos/gen_temas.py`).
El bajo de partida es el del plan: La | Sol♯–La | Re | Mi | La–Sol♮ | Fa♯ | Re–Re♯ | Mi (antecedente) y el
consecuente que llega por Re–Mi a La.

## Los candidatos

| | Idea | Célula | Riesgo que se vio al escribirlo |
|---|---|---|---|
| **A** | gira en torno al Do♯5: nota repetida y bordadura en semicorcheas, chispa de 3.ª a contratiempo (Mi5); la continuación sube por escala al Sol♮/La5 | corchea – 2 semicorcheas – corchea – corchea | ritmo poco variado en 16 c. (aviso [ritmo]) |
| **B** | sube por grados con suspiros (corchea con puntillo y semicorchea) | escala que sube y suspiro | más «de estudio»: la escala por compás |
| **C** | nota repetida y salto de 8.ª a contratiempo (La4–La5) | salto de 8.ª | cima Si5 en tres sitios (aviso [melodía]) |

Analizador (16 c.): 0 errores en los tres; los avisos comunes son del acompañamiento de prueba (bajo en rejilla,
piano sin voz interior), que no se juzga aquí.

## Prueba de potencial (tema.potencial)

`candidatos/rb29-potencial-{a,b,c}.ly` (8 c.): fragmentación de la célula en 4 c., secuencia de 2 eslabones (IV–V)
y cambio de modo (la menor). Los tres se dejan fragmentar y secuenciar; A y B se oyen como la misma célula en
menor; C pierde el carácter en el cambio de modo (el salto de 8.ª se vuelve gesto genérico). En A, la
fragmentación da directamente la retransición (c. 29–32) y la cabeza que vuelve sola.

## Ancla (eleg.ancla): cada candidato frente a dos estribillos reales

Montaje: `ancla/experimento.toml` con `docs/investigacion/ancla-tema/montar_ancla2.py` (reducción a melodía,
bajo y armonía; el real transportado a la mayor y a su registro). Anclas del corpus de anclas (no del examen):
Mozart K. 458/IV y K. 428/IV, los primeros 16 c. del estribillo. 12 juicios J2 a ciegas, un subagente nuevo por
juicio, los dos órdenes; respuestas en `ancla/respuestas/`, registro en `juicios.jsonl` (local: el examen no
escribe en `evaluacion/`).

| Candidato | frente a K. 428/IV | frente a K. 458/IV | Válidos | Brutos |
|---|---|---|---|---|
| **A** | gana 2–0 (uno descartado: nombra una obra real) | 1–1 (la derrota, con confianza 2) | **2–0** | 3–1 |
| B | gana 2–0 | pierde 0–2 (uno descartado) | 2–1 | 2–2 |
| C | 1–1 | pierde 0–2 | 1–3 | 1–3 |

**Elegido: A**, el único que no pierde con ninguna de las dos anclas. Lo que los jueces le reconocen: la
pregunta sin bajo de los c. 1–2 que se reconoce, la subida por notas repetidas, la repetición que «insiste y
cambia de luz», el bajo como línea (La–Sol–Fa♯ · Re–Re♯–Mi) con el Sol♮ dentro de esa línea. Lo que le
reprochan: la armonía quieta en la presentación y la séptima doblada en el c. 5 (Sol5 sobre Sol2).

## Cambios al tema tras el ancla

- c. 5 y 13: la escala de la continuación salta a La5 en lugar de quedarse en Sol5. El Sol♮ (la promesa) queda
  solo en el bajo en A1, y la melodía lo canta por primera vez en el regreso (c. 37, sobre Do♯3): la promesa
  sube del bajo a la melodía. Lo pidieron dos juicios (la 7.ª doblada y las 8.as Sol5/Sol2 → Fa♯5/Fa♯2).
- c. 14: Sol5 → La5 por lo mismo.

Motivo del plan (`[motivo]`): la célula de A, ritmo corchea – semicorchea semicorchea – corchea – corchea.
