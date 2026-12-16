# Encargo: «La carta sin enviar», tarantela en sol menor (examen, danza-compuesta, m29)

> F0. Lo fijado por el encargo del examen (`examen/encargos.toml`, `id = "danza-compuesta"`) no se sortea; lo
> demás, con las semillas (`references/semillas.md`).

| Campo | Valor | Origen |
|---|---|---|
| Plantilla instrumental | violin-piano | encargo |
| Estilo | romántico | encargo |
| Carácter / tipo | rápido: danza en compás compuesto (tarantela con rasgos de giga) | encargo («giga o tarantela»); se elige tarantela por el motor de corcheas y la anacrusa |
| Tonalidad | sol menor; B en si♭ mayor | encargo |
| Compás | 6/8, con anacrusa | encargo |
| Tempo | ♩. = 112 | encargo (bajo el techo de 144, `tempo.techo`) |
| Duración objetivo | 42 c. ≈ 45 s (0,75 min × 112 ÷ 2) | encargo: 36–44 c. |
| Forma | A (16: 8 + 8) · B en si♭ mayor (12) con su retransición (4) · A′ (10, cierra en la tónica) | encargo; el reparto interno, criterio (F3) |
| Imagen poética | «Una carta que no se llegó a enviar» (n.º 1) | semilla (2.ª tirada) |
| Recurso firma | «Ostinato rítmico del piano que se transforma en cada sección» (n.º 12) | semilla |
| Modo | autónomo | encargo del examen |
| Versión del método | 2 (método 2.4 + P1–P5 de `references/concepcion.md`; `[obra] version_metodo = 2`) | encargo del examen |

## Petición literal (encargo del examen)

> Danza rápida en compás compuesto (giga o tarantela) para violín y piano, en sol menor, 6/8, ♩. = 112, con
> anacrusa, de 36 a 44 compases. A de 16 c. (dos frases de 8), B de 12 a 16 c. en si♭ mayor y A′ de 8 a 12 c. que
> cierra en la tónica. Motor de corcheas, pero con un tema reconocible. Estilo romántico.

## Semillas tiradas y descartadas

- Carácter, tonalidad, compás y forma: fijados por el encargo; no se tiran.
- Imagen (1–20), 1.ª tirada → 14, «Una oración sin palabras» → **descartada**: pide un lento recogido, choca con
  una danza rápida de motor.
- Imagen, 2.ª tirada → 1, «Una carta que no se llegó a enviar» → **aceptada**: el motor de corcheas es la pluma
  que corre; B en si♭ mayor, la frase tierna a quien va dirigida; la palabra que no se escribe es la promesa (el
  Do♯ / Re♭, ver el plan); A′ dobla la carta y la guarda: cierra.
- Recurso firma (1–20) → 12, «Ostinato rítmico del piano que se transforma en cada sección» → **aceptado**:
  encaja con el motor de la tarantela y con `tex.figura` (una figura por sección, que cambia en las costuras).

## Comprobación contra el catálogo

- Últimas 3 obras de `obras/catalogo.md`: Scherzo del reloj (sol mayor, 3/4, canon en el regreso), Vals del
  último baile (do menor, 3/4, promesa Mi♮), Nocturno de las dos orillas (fa♯ menor, 6/8 lento, promesa Sol♮ que
  se hace napolitana). No se repite la tonalidad (sol menor) ni la forma (ternaria breve de danza); el recurso
  firma (ostinato que se transforma) es nuevo. La promesa (Do♯ = Re♭ enarmónico) es de otra clase que la del
  Nocturno (♭2̂ → napolitana): aquí es el ♯4̂ que se reinterpreta como ♭3̂ de si♭ y vuelve como la 6.ª aumentada.
- Carácter: rápido → paquete `references/paquetes/rapido.md` (leído entero).
