# Prueba 20: el Anticipatory Music Transformer como oyente

## (a) Oficio: maestro frente a menor (corpus pedagógico)

- ganancia: maestros 0.787 (n 32), menores 1.051 (n 51); AUC (maestro > menor) 0.50, p 0.519
- ic: maestros 2.378 (n 32), menores 1.142 (n 51); AUC (maestro > menor) 0.78, p 0.000

## (b) Popularidad dentro de cada colección (Spearman con log reproducciones centrado por álbum)

29 colecciones, 176 piezas.

| Colección | piezas | ganancia | ic |
|---|---|---|---|
| 25 estudios op. 100 (Burgmüller) | 18 | -0.28 | +0.05 |
| Canciones sin palabras | 6 | +0.09 | +0.37 |
| Cuarteto con piano K 478 (Mozart) | 3 | +0.50 | +0.50 |
| Cuarteto op. 18/4 (Beethoven) | 4 | +0.40 | +0.00 |
| Cuartetos K 387 y K 421 (Mozart) | 8 | -0.12 | +0.02 |
| Cuartetos op. 76/2 y op. 76/3 (Haydn) | 8 | +0.67 | +0.55 |
| Impromptus D 899 y D 935 | 8 | -0.74 | -0.43 |
| Kinderszenen op. 15 | 7 | +0.46 | +0.07 |
| Las estaciones op. 37a | 3 | +0.50 | +0.50 |
| Nocturnos (Chopin) | 3 | +0.50 | -0.50 |
| Partitas para violín BWV 1004 y BWV 1006 (Bach) | 8 | -0.26 | -0.24 |
| Piezas líricas (Grieg) | 3 | -0.50 | +0.50 |
| Piezas románticas op. 75 (Dvořák) | 4 | -1.00 | -0.40 |
| Preludios op. 28 | 10 | +0.01 | -0.24 |
| Sonata Hob. XVI:27 (Haydn) | 3 | -0.50 | +0.50 |
| Sonata Hob. XVI:28 (Haydn) | 3 | -0.50 | +1.00 |
| Sonata para violonchelo op. 69 (Beethoven) | 3 | -1.00 | -0.50 |
| Sonata para violín K 379 (Mozart) | 3 | -0.87 | +0.87 |
| Sonata para violín y clave BWV 1017 (Bach) | 4 | -0.40 | -0.40 |
| Sonatas K 331 y K 545 (Mozart) | 5 | -0.60 | -0.90 |
| Sonatas op. 2/1, op. 10/2 y op. 79 (Beethoven) | 9 | -0.32 | -0.08 |
| Sonatas op. 49 (Beethoven) | 4 | +0.40 | +0.00 |
| Sonatas para violín HWV 361 y HWV 370 (Händel) | 7 | -0.04 | +0.21 |
| Sonatina op. 20 n.º 1 (Kuhlau) | 3 | -0.50 | +0.50 |
| Sonatina op. 36 n.º 1 (Clementi) | 3 | -0.50 | +0.50 |
| Suite para violonchelo n.º 1 BWV 1007 (Bach) | 7 | -0.46 | +0.00 |
| Suites francesas BWV 816 y BWV 817 (Bach) | 6 | -0.66 | +0.43 |
| Álbum para la juventud op. 39 (Chaikovski) | 3 | -0.50 | +0.50 |
| Álbum para la juventud op. 68 | 20 | -0.19 | -0.19 |
| **media ponderada** | 176 | **-0.20** | **+0.03** |
| colecciones con signo + | | 9 de 29 | 16 de 29 |

## (c) Original frente a la revisión de Claude

- todos (48 pares): «original» con más ganancia de contexto en 27 (56 %); con menos IC_amt en 34 (71 %)

## Prueba 17: definitiva frente a primera versión (Bach)

- corales de igual longitud (8 pares): «definitiva» con más ganancia de contexto en 4 (50 %); con menos IC_amt en 3 (38 %)
- los demás (salvo 872a preludio) (9 pares): «definitiva» con más ganancia de contexto en 7 (78 %); con menos IC_amt en 5 (56 %)

