# Encargo: Allegro brillante para violín y piano (examen, `rapido-brillante`, versión m29)

> F0. Lo que fija el encargo del examen (`examen/encargos.toml`, id `rapido-brillante`) y lo que se decidió con
> las semillas (`references/semillas.md`). Modo autónomo, desde cero.

| Campo | Valor | Origen |
|---|---|---|
| Plantilla instrumental | violín y piano (`plantillas/violin-piano.ly`) | encargo |
| Estilo | romántico temprano | encargo |
| Carácter / tipo | rápido: la primera página de un rondó (estribillo – copla – estribillo) | encargo |
| Tonalidad | la mayor; copla en fa♯ menor (la relativa; el encargo deja elegir mi mayor o fa♯ menor) | encargo · criterio (la imagen pide sombra en la copla; la dominante quedaría para la retransición) |
| Compás | 2/4 | encargo |
| Tempo | Allegro brillante, ♩ = 132 (bajo el techo de 144, `tempo.techo`) | encargo |
| Duración objetivo | 48 c. × 2 ÷ 132 ≈ 0,73 min (≈ 44 s) | encargo (40–48 c.) |
| Forma | estribillo (16) – copla en fa♯ menor (16, con la retransición dentro) – estribillo (16) que cierra en la tónica | encargo |
| Imagen poética | «Danza de sombras a la luz de una hoguera» (n.º 16) | semilla (2.ª tirada) |
| Recurso firma | Silencio general (calderón) antes del clímax (n.º 9) | semilla |
| Modo | autónomo | encargo del examen |
| Versión del método | 2 (método 2.4 + técnicas de concepción P1–P5; `[obra] version_metodo = 2`) | encargo del examen |

## Petición literal (encargo del examen)

> Allegro brillante para violín y piano, en la mayor, 2/4, ♩ = 132, de 40 a 48 compases. La primera página de un
> rondó: estribillo de 16 c., copla de 16 c. en mi mayor o en fa♯ menor, y vuelta del estribillo (16 c.) que cierra
> en la tónica. Brillo de violín (cuerdas cruzadas, staccato, escalas) con un tema que se pueda cantar. Estilo
> romántico temprano.

## Semillas tiradas y descartadas

- Carácter, tonalidad, compás y forma: fijados por el encargo; no se tiran.
- Imagen, 1.ª tirada (`random.randint(1, 20)`) → 14, «Una oración sin palabras» → **descartada**: es una imagen de
  lento recogido y no casa con un Allegro brillante.
- Imagen, 2.ª tirada → 16, «Danza de sombras a la luz de una hoguera» → **aceptada**: la hoguera da el brillo (chispas
  en *staccato*, el violín que cruza cuerdas como una llama que parpadea) y las sombras dan la copla en fa♯ menor.
- Recurso firma (`random.randint(1, 20)`) → 9, «Silencio general (calderón) antes del clímax» → **aceptada**: el
  estribillo final se para en seco antes de la última subida, como una llama que se encoge antes de avivarse.

## Comprobación contra el catálogo

- Últimas 3 obras de `obras/catalogo.md`: Scherzo del reloj (sol mayor, 3/4, canon en el regreso), Vals del último
  baile (do menor, 3/4, la promesa del Mi♮ y la «puerta»), Nocturno de las dos orillas (fa♯ menor, 6/8, napolitana en
  el clímax). No se repite tonalidad, forma ni recurso firma.
- El Rondó brillante (14-12-2026) también estaba en la mayor con un episodio en fa♯ menor y la promesa del Fa♮: aquí la
  tonalidad la fija el encargo, y para no rehacer aquella obra la promesa será otra nota (el Sol♮, ♭7̂; ver
  `plan.toml`) y el silencio general, el recurso firma.
- Carácter: rápido → paquete `references/paquetes/rapido.md` (leído entero antes de F2).
