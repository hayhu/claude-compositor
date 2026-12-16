# Hipótesis registradas antes de medir (14-12-2026)

Escritas antes de generar los pastiches y antes de calcular ningún rasgo en ellos. Lo único que se
sabía era lo que dicen los jueces del experimento 2 (`docs/calibracion-discriminacion/resultados.md`,
§8.2): la melodía del maestro «es un esqueleto de acordes» y el pastiche «canta, tiene arco y una cima
ganada y varía la segunda mitad». Y que, en `memorabilidad-temas.md`, ningún rasgo de superficie
separó los temas célebres de los de control.

«M > P» = más alto en el maestro que en su pastiche, en el mismo fragmento y sobre el mismo plan.

## Familia principal (entran en la corrección de Holm)

| # | Rasgo | Dirección | Por qué |
|---|---|---|---|
| H1 | proporción de notas del acorde (por duración) | M > P | lo que dicen los jueces: el maestro escribe con las notas del acorde |
| H2 | proporción de saltos (≥ 3 semitonos) entre notas seguidas de la frase | M > P | idem: el pastiche «canta» por grados |
| H3 | disonancias acentuadas (apoyaturas y retardos) por compás | M > P | la expresión del maestro está en la disonancia en el tiempo; el pastiche «correcto» la evita |
| H4 | cima de frase en el centro (la nota más aguda de cada frase entre el 40 y el 80 % de la frase) | M < P | el arco de manual («cima ganada») es del pastiche |
| H5 | parecido con un arco (correlación del contorno de cada frase con una parábola) | M < P | idem |
| H6 | compresibilidad de la secuencia de intervalos y ritmos (LZ77) | M > P | el maestro repite y varía una célula (economía) |
| H7 | entropía de las duraciones | M < P | el pastiche varía el ritmo «por variar» |
| H8 | síncopas (ataques fuera del pulso que se prolongan sobre el pulso) por compás | M > P | el maestro juega con el metro |
| H9 | movimiento contrario melodía–bajo (entre ataques comunes) | M > P | oficio contrapuntístico |
| H10 | entropía de los intervalos melódicos | M < P | el maestro tiene un vocabulario de intervalos más concentrado |
| H11 | final de frase en nota larga sobre grado estable (1, 3 o 5 de la tónica local) | M < P | el pastiche cierra de forma previsible |
| H12 | IC medio de la melodía (modelo de expectativa, LTM + STM, sin la propia pieza en el LTM) | M > P | el modelo de lenguaje elige la continuación más probable: su melodía sorprende menos |

## Exploratorios (sin corrección; solo para describir)

Notas de paso y bordaduras por posición métrica, escapadas, anticipaciones, recuperación del salto,
posición de la cima global, ámbito, notas por pulso, relación ritmo–contorno, intervalos fuertes con
el bajo en los tiempos, relleno (notas de la melodía por ataque del bajo), autosimilitud por ventanas,
entropía de los grados, notas largas como metas.

## Protocolo

- Unidad: el fragmento (16–32 compases según el compás). Pares: el fragmento del maestro y su pastiche.
- Prueba por rasgo: signo de la diferencia en los pares (binomial bilateral) y Wilcoxon; Holm sobre
  H1–H12, α = 0,05. «Sobrevive» exige p de Holm < 0,05 y la dirección registrada.
- Clasificador: regresión logística L2 sobre las diferencias de los pares (sin intercepto; equivale a
  la logística condicional), evaluada dejando un par fuera; y una logística con todos los maestros
  del corpus frente a los pastiches, con validación cruzada por obra. Medida principal: precisión en
  pares (el maestro puntúa por encima de su pastiche). Prueba por permutación: se invierte el signo
  de pares al azar y se rehace todo el procedimiento.
- Potencia (honestidad): con 25–30 pares, una diferencia que aparece en el 70 % de los pares da
  p ≈ 0,04 sin corregir; tras Holm sobre 12, solo sobrevive lo que está en ≥ 80–85 % de los pares.
