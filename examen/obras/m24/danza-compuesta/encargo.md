# Encargo: Tarantela en sol menor (examen m24, `danza-compuesta`)

> F0. Lo que pidió el encargo y lo que se decidió. Una línea por campo. Es un encargo **fijo** del examen
> (`examen/encargos.toml`): nada de lo que fija se sortea.

| Campo | Valor | Origen |
|---|---|---|
| Plantilla instrumental | violín y piano (`violin-piano`) | encargo |
| Estilo | romántico | encargo |
| Carácter / tipo | rápido; danza en compás compuesto: **tarantela** (de las dos que admite, giga o tarantela) | encargo; la tarantela, criterio (romántico y en menor: la giga es barroca) |
| Tonalidad | sol menor; B en si♭ mayor | encargo |
| Compás | 6/8, con anacrusa (de corchea) | encargo (la anacrusa de corchea, criterio: la de la tarantela) |
| Tempo | ♩. = 112 | encargo (bajo el techo, `tempo.techo`) |
| Duración objetivo | 42 c. + anacrusa ≈ 45 s (36–44 c.) | encargo |
| Forma | A 16 (8 + 8) – B 14 en si♭ (8 + 4 + 2 de retransición) – A′ 8 + coda 4 (12) | encargo; los repartos dentro de los márgenes, criterio |
| Imagen poética | Una tarantela que se oye de lejos en una plaza: el tamboril insiste en una nota, alguien canta encima en mayor, y el tamboril vuelve con otro paso | criterio |
| Recurso firma | La célula del tamboril (tres corcheas que bordan una nota y el suspiro de semitono ♭6–5, Mi♭–Re), que en B se aumenta a notas largas que cruzan la barra y en la retransición se disminuye a semicorcheas | criterio |
| Modo | autónomo | encargo |
| Versión del método | 2 (método 2.4 «canon»; `[obra] version_metodo = 2`) | encargo |

## Petición literal (campo `encargo` de `examen/encargos.toml`)

> Danza rápida en compás compuesto (giga o tarantela) para violín y piano, en sol menor, 6/8, ♩. = 112, con
> anacrusa, de 36 a 44 compases. A de 16 c. (dos frases de 8), B de 12 a 16 c. en si♭ mayor y A′ de 8 a 12 c. que
> cierra en la tónica. Motor de corcheas, pero con un tema reconocible. Estilo romántico.

## Semillas tiradas y descartadas

- Ninguna: el encargo fija tonalidad, compás, tempo, plantilla, forma y longitud (reglas del examen). Lo que queda
  libre (la danza concreta, la imagen, el recurso firma, la anacrusa de corchea, los repartos 8 + 8 / 8 + 4 + 2 /
  8 + 4) se decide por criterio y se anota arriba.

## Comprobación contra el catálogo

- Últimas 3 obras de `obras/catalogo.md`: Scherzo del reloj (sol mayor, 3/4, canon en el regreso), Vals del último
  baile (do menor, 3/4, la puerta iv–N6–V), Nocturno de las dos orillas (fa♯ menor, 6/8 lento, napolitana en el
  clímax).
- La tonalidad (sol menor) y la forma las fija el examen. El recurso firma no repite ninguno (ni canon ni
  napolitana). El clímax del Nocturno es armónico: aquí será **rítmico** (hemiolia), `clim.tipo`.
- La Tarantela en mi menor del catálogo tenía el violín en pizzicato «de guitarra» bajo el canto del piano: aquí
  el piano también canta B (el encargo lo pide cantable), pero el violín no va en pizzicato, para no repetir la
  huella (`memoria/errores-frecuentes.md`, H8).

## Carácter y paquete

Rápido (♩. = 112, por encima de 100 pulsos): paquete `references/paquetes/rapido.md`, leído entero.
