# Encargo: Allegro brillante en la mayor (examen, encargo `rapido-brillante`, método m24)

> F0. Lo que pidió el encargo y lo que se decidió (por azar o por criterio). Una línea por campo.

| Campo | Valor | Origen |
|---|---|---|
| Plantilla instrumental | violin-piano | encargo (examen/encargos.toml) |
| Estilo | romántico temprano | encargo |
| Carácter / tipo | Allegro brillante, principio de rondó (carácter «rapido», paquete `rapido.md`) | encargo |
| Tonalidad | la mayor (copla en mi mayor) | encargo (la copla: mi mayor, criterio: la dominante de la tabla de `caracteres.md` §3) |
| Compás | 2/4, sin anacrusa | encargo |
| Tempo | ♩ = 132, tempo base único (`tempo.techo`, `tempo.base`) | encargo |
| Duración objetivo | 48 c. ≈ 44 s (48 × 2 ÷ 132 = 0,73 min) | encargo (48, dentro de 40–48) |
| Forma | estribillo 16 – copla 16 en mi mayor – estribillo 16 que cierra en la tónica | encargo |
| Imagen poética | «Una tormenta que se aleja» (semilla 5, n.º 4), leída en brillante: un chaparrón de verano que pasa y la plaza vuelve a brillar | semilla, reinterpretada |
| Recurso firma | Silencio general (calderón) antes del clímax (semilla 6, n.º 9): en el estribillo final, la cadencia se queda en el aire y tras el silencio el tema estalla en la cima | semilla |
| Modo | autónomo | encargo |
| Versión del método | 2 (método 2.4 «canon»; `[obra] version_metodo = 2`) | método |

## Petición literal del encargo

> Allegro brillante para violín y piano, en la mayor, 2/4, ♩ = 132, de 40 a 48 compases. La primera página de un
> rondó: estribillo de 16 c., copla de 16 c. en mi mayor o en fa♯ menor, y vuelta del estribillo (16 c.) que cierra en
> la tónica. Brillo de violín (cuerdas cruzadas, staccato, escalas) con un tema que se pueda cantar. Estilo romántico
> temprano.

## Semillas tiradas y descartadas

- Lo que fija el encargo (tonalidad, compás, tempo, plantilla, forma, longitud) no se sortea.
- Imagen (semilla 5, `randint(1, 20)`) → 4, «Una tormenta que se aleja» → aceptada, leída como chaparrón que pasa
  (la copla, nublada por el Sol♮ de la promesa; el estribillo final, el sol que vuelve).
- Recurso firma (semilla 6, `randint(1, 20)`) → 9, «Silencio general antes del clímax» → aceptado: en una página de
  48 c. es la única sorpresa de forma que cabe sin añadir material (`sup.sorpresa-forma`).
- Promesa (criterio, no semilla): el Sol♮ (la sensible olvidada). Se descartó el Fa♮ (♭6) porque es la promesa del
  Rondó brillante, también en la mayor.

## Comprobación contra el catálogo

- Últimas 3 obras de `obras/catalogo.md`: Scherzo del reloj (sol mayor, 3/4, scherzo), Vals del último baile (do
  menor, 3/4, vals), Nocturno de las dos orillas (fa♯ menor, 6/8). No se repite tonalidad, compás ni forma. El
  Rondó brillante (la mayor, 2/4, rondó, promesa Fa♮) es anterior a las tres, pero comparte tonalidad y género por
  encargo: no se repite su promesa ni su célula (tres semicorcheas repetidas).
- Clímax de la última obra (Nocturno): napolitana en ff, armónico-registral. El de esta: rítmico y de ruptura
  (silencio general y el tema que estalla con la capa de semicorcheas), sobre IV (`clim.tipo`).
