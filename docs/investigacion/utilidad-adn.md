# ¿Nos sirve la biblioteca de ADN?

Pregunta del usuario (13-12-2026): «¿Crees que la biblioteca de ADN nos puede servir?»

## Respuesta corta

Sí, pero como **brújula**, no como receta. La prueba de la Romanza en sol lo ha demostrado mejor que
cualquier argumento.

## Lo que ha enseñado la Romanza en sol

- La v1 se construyó sobre todo con el análisis de **una** obra (`modelos/romanza-dvorak.md`, op. 75 n.º 1):
  el bajo por grados, la caída de octava y los acordes a contratiempo.
- Las medidas salieron perfectas:
  - distancia de estilo 0,03 frente a Dvořák;
  - sin copia;
  - 0 errores.
- Aun así, los jueces ciegos la detectaron en el 80 % de los pares. Al compararla con *otras* obras de
  Dvořák, el esqueleto de la op. 75 n.º 1 se leía como un cliché («el Canon de Pachelbel»).
- Lo que los jueces vieron como Dvořák auténtico está en lo **común** a muchas obras:
  - cromatismo por semitono en el bajo;
  - 7.as disminuidas;
  - bordaduras cromáticas;
  - bajo con vida propia;
  - floreos irregulares.

  Eso es justo lo que recoge una ficha de ADN, y no un modelo.

## Para qué sirve cada capa

| Capa | Qué da | Riesgo si se usa sola |
|---|---|---|
| `adn/<compositor>.md` | El idioma: los hábitos que se repiten en muchas obras | Prosa general; hay que convertirla en decisiones concretas |
| `modelos/<obra>.md` | Un procedimiento probado (forma, proporciones, un recurso central) | Calcar su esqueleto (lo que le pasó a la Romanza v1) |
| Corpus + `perfil_estilo.py` | Medidas comparables (intervalos, ritmo, armonía) | Medidas «perfectas» que no garantizan autenticidad (distancia 0,03 y 80 % detectada) |
| Falsificador | El juicio de un oído experto, a ciegas | Coste: 6 jueces por ronda |

## Cómo sacarle más partido

1. **ADN antes que modelo.** El plan de una obra «a la manera de» debe citar al menos 4 hábitos de la ficha de ADN, sacados de obras distintas. Del modelo se toma solo el procedimiento central.
2. **Convertir cada ficha en medidas.** Cada rasgo medible de una ficha (p. ej. «el bajo se mueve por semitono en las cadencias») debería tener su medida en `perfil_estilo.py`. Así la distancia mide el idioma y no solo la estadística general.
3. **Hábitos y delatores, juntos.** A cada ficha se le puede añadir una sección «qué delataría a un imitador», alimentada por las rondas del falsificador (`autenticidad.md`).
4. **Bandas sonoras.**
   - Las fichas de cine (Barry, Morricone, Williams, Zimmer…) solo describen: no hay partituras libres para medir.
   - Sirven para encargos de carácter («un tema de aventura», «un ostinato que crece»), no para falsificar.
5. **Comprobación manual.** Algunas afirmaciones de las fichas salen de fuentes secundarias o de memoria. Hay que contrastarlas con partitura antes de usarlas como regla, sobre todo las de cine.
