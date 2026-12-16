# La huella del método: por qué dos imitaciones distintas suenan «hechas igual»

> Origen: escucha a ciegas H8 (14-12-2026). El usuario dijo de la Romanza en sol (Dvořák) y
> del Largo en do (Vivaldi) que «eran parecidas en la forma que estaban hechas» y que «les
> faltaba algo original». El Arioso en re (Bach) «cambiaba más» y pasó por auténtico.
> Herramienta: `herramientas/huella.py`.

## Método

- Cada imitación se mide con las 55 medidas de `perfil_estilo.py`.
- Cada medida se tipifica (z) con las 19 obras reales del corpus.
- Para cada medida se calcula cuánto se desvía la obra de la media de **su propio** autor.
- Una medida es **huella** si las obras se desvían en la misma dirección aunque imiten a
  autores distintos.

## Resultado

**Distancia.**
- La Romanza y el Largo están a 1,39 entre sí.
- Una obra real de Dvořák y otra de Vivaldi están, de media, a 1,53.
- Nuestras dos imitaciones se parecen entre sí más que sus modelos, a pesar de que imitan
  estilos opuestos.

**La huella de las tres imitaciones** (lo que hacemos siempre):

| Medida | Romanza | Largo | Arioso | Dvořák real | Vivaldi real | Bach real |
|---|---:|---:|---:|---:|---:|---:|
| % de 3.as en la melodía | 29,9 | 30,6 | 26,3 | 16,3 | 14,6 | 12,5 |
| % de pulsos con disonancia en la melodía | 14,8 | 22,1 | 32,1 | 9,2 | 10,0 | 12,2 |
| Apoyaturas por 8 compases | 4,4 | 6,1 | 4,2 | 2,0 | 2,4 | 2,8 |
| % de notas en repeticiones literales | 0 | 14,8 | 0 | 24,1 | 35,4 | 29,9 |
| % de células de 4 notas que reaparecen | 23,6 | 9,3 | 16,9 | 55,2 | 38,6 | 33,3 |
| % de acordes disminuidos | 7,1 | 2,9 | 1,8 | 12,9 | 6,7 | 8,7 |
| Notas por pulso | 0,9 | 1,8 | 1,7 | 1,8 | 2,4 | 2,7 |

**Lo que separa al Arioso de la Romanza y el Largo:** las dos obras detectadas lo comparten;
el Arioso, no.

| Medida | Romanza | Largo | Arioso | Dvořák | Vivaldi |
|---|---:|---:|---:|---:|---:|
| % de fundamentales que suben una 5.ª | 17,4 | 17,6 | 8,9 | 12,4 | 10,2 |
| % de fundamentales por grado | 14,5 | 17,6 | **50** | 22,9 | 30,0 |
| % de movimientos del bajo por grado conjunto | 3,6 | 13,6 | **39,3** | 15,2 | 20,9 |
| % de notas con puntillo | 17 | 17,2 | 6,4 | 10,6 | 10,6 |

## Lectura

1. **La melodía se escribe sobre los acordes.** Las 3.as duplican a las del repertorio: la
   melodía recorre las notas del acorde. Es la firma de componer el acorde primero.
2. **Con el bajo pasa lo mismo.** En la Romanza y el Largo, el bajo salta de fundamental en
   fundamental y casi no camina por grados. Las fundamentales van y vuelven por 5.as (I–V–I).
   El Arioso, rehecho desde el bajo, camina: la mitad de sus fundamentales se mueven por grado.
3. **La expresión se pone como adorno.** Hay 2–3 veces más apoyaturas y disonancias que en el
   repertorio, porque cada compás lleva su «toque expresivo». Es el catálogo de la ronda 4 de
   `autenticidad.md`, ahora medido.
4. **El hallazgo menos intuitivo: los maestros repiten más que nosotros.** En Dvořák reaparece
   el 55 % de las células de 4 notas, y en Vivaldi el 39 %. Los dos repiten literalmente un
   cuarto o un tercio de las notas. Nosotros inventamos una célula nueva en cada compás.
   - Lo que el usuario oyó como «cambiar» no es inventar material nuevo. Es una célula
     obstinada que la línea lleva a sitios nuevos: otro grado, otro registro, otra armonía.
   - Inventar sin parar suena a lista. Desarrollar una célula suena a pensamiento.
5. **El tic rítmico.** Hay demasiado puntillo, y la Romanza va lenta, con menos de una nota
   por pulso.

## Remedio, medible

En el modo modelo, la línea va primero.

- **Esqueleto.** Notas largas y bajo, con el bajo por grado al menos en un 20–40 % de sus
  movimientos. Las fundamentales se mueven por grado o bajando por 5.as, sin oscilar entre I y V.
- **Una célula obstinada.** Debe reaparecer en ≥ 35 % de las células de 4 notas. Se transforma
  por transporte, inversión o cambio de armonía, y alguna vez se repite literal, como eco o
  como repetición de media frase.
- **Melodía.** 3.as ≤ 20 %, apoyaturas ≤ 2,5 por 8 compases y puntillo ≤ 12 %.
- **Comprobación.** `huella.py` sobre la obra nueva y las anteriores no debe dar ninguna
  desviación compartida > 1 z.

## Medida al cerrar H8 (14-12-2026): Largo v6, Romanza v10, Arioso

Hay tres desviaciones que comparten las tres obras, frente al estilo de su propio modelo:

| Medida | Romanza | Largo | Arioso | Modelo (media) |
|---|---:|---:|---:|---:|
| Melodía: % de intervalos de 3.ª | 33 (z +2,3/+2,5) | 35 (z +3,0) | 26 (z +2,1) | 16 · 15 · 12,5 |
| Melodía: % de células de 4 notas que reaparecen | 12,5 | 12 | 17 | 55 · 38 · … |
| Armonía: % de acordes invertidos | 22–28 | 22 | 16 | 43 · 29 · 41 |

Es la huella de cómo compongo:
- **Demasiadas terceras.** Pienso la melodía como arpegio del acorde.
- **Pocas células que vuelven.** Invento material nuevo en lugar de transformar una célula.
- **Bajo poco invertido.** Escribo un bajo de fundamentales.

La regla «la línea primero» de la skill (modo modelo, punto 2) ataca las tres. En estas obras solo se
corrigió en parte: las tres siguen siendo el hueco abierto para las próximas imitaciones.
