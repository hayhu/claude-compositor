# Encargo: Scherzo del reloj

> F0. Lo que pidió el usuario y lo que se decidió (por azar o por criterio). Una línea por campo.

| Campo | Valor | Origen |
|---|---|---|
| Plantilla instrumental | violonchelo y piano | semilla (1 = violín, 2 = violonchelo → 2), dentro de lo que permite el encargo |
| Estilo | romántico | por defecto del proyecto |
| Carácter / tipo | scherzo con trío lírico | semilla §1: 8 (fantasía) descartada, 7 (scherzo) aceptada |
| Tonalidad | Sol mayor (trío en Do mayor) | semilla §2: 8 |
| Compás | 3/4 a un pulso | lo fija el carácter (semillas.md: el scherzo va en 3/4 a uno); la tirada de compás (10 = 2/4) no se usa |
| Tempo | ♩. = 76 (blanca con puntillo; ♩ = 228), un solo tempo base en toda la obra | criterio: caracteres.md §4 (♩. 80–100) bajado por el techo del usuario (≤ 144 pulsos/min; 76 pulsos/min aquí) y su preferencia por un tempo estable |
| Duración objetivo | ≈ 2 min 15 s (164 compases) | encargo (2–3 min) y perfil de gusto («ir hacia 2 minutos») |
| Forma | ternaria: scherzo (binaria redondeada) – trío – scherzo abreviado + coda | semilla §4: 4 (ternaria A B A' + coda); andamio: Beethoven op. 69, II |
| Imagen poética | Un reloj que se detiene | semilla §5: 15 |
| Recurso firma | Canon entre la cuerda y el piano en el regreso del tema | semilla §6: 4 |
| Modo | autónomo | encargo |
| Versión del método | 2 (dúo primero; `[obra] version_metodo = 2`) | encargo |

## Petición literal del usuario

> La primera obra con el método 2, en modo autónomo. El usuario no está en el bucle. Plantilla:
> violín y piano, o violonchelo y piano; decide con las semillas. Gusto conocido: el Rondó
> brillante es su favorito; no le gustan los comienzos lentos y graves; lo rápido, sin pasar de
> ♩ ≈ 144; prefiere un tempo base estable. Decide carácter, forma y tonalidad con las semillas y
> sin repetir las últimas obras del catálogo. Lo natural es algo con energía y lirismo, de 2–3
> minutos. Usa una obra real de andamio del mismo carácter, con su mapa de repetición.

(Encargo transmitido por el coordinador; resumen fiel.)

## Semillas tiradas y descartadas

`random.SystemRandom()`, una tirada por tabla de `semillas.md`:
- carácter: 8 (fantasía) → **descartada**: «secciones contrastantes, aire improvisado» pide varios
  tempos y muchas secciones, justo lo que el usuario no quiere (tempo base estable) y lo que el
  método 2 corrige (≤ 2 secciones por minuto). Nueva tirada: **7 (scherzo/capricho) → aceptada**:
  energía (el scherzo) y lirismo (el trío), como pide el encargo.
- tonalidad: **8 (Sol mayor) → aceptada**. Excelente en el violonchelo (cuerdas Sol y Re al aire).
- compás: 10 (2/4) → no se usa: el scherzo implica 3/4 (dependencia de `semillas.md`). Además, las
  dos últimas obras rápidas (Rondó, Csárdás) eran en 2/4.
- forma: **4 (ternaria A B A' + coda) → aceptada**: es la forma natural scherzo–trío–scherzo.
- imagen: **15 (un reloj que se detiene) → aceptada**: da la célula de notas repetidas («tic-tac»)
  y un recurso de forma (el pulso que se salta y, al final, se para un instante).
- recurso firma: **4 (canon entre la cuerda y el piano en el regreso del tema) → aceptada**: es el
  único cambio colocado del regreso del scherzo (la capa que se añade), dos relojes que no van a la
  par.
- plantilla: tirada 1–2 → **2 (violonchelo y piano)**. Riesgo conocido: el grave lento (Csárdás). Se
  evita: el scherzo empieza rápido y en el registro medio (cuerdas Re y La); el trío canta en la
  cuerda La, no en la Do.

## Comprobación contra el catálogo

- Últimas 3 obras de `obras/catalogo.md`: Tarantela en mi menor (6/8, sonatina, violín), Rondó
  brillante (La mayor, 2/4, rondó, violín), Csárdás (sol menor, 2/4, lassú + friss, violonchelo).
- Tonalidad: Sol mayor no está en las tres (la Csárdás es sol **menor**; el homónimo, no la misma).
- Forma: scherzo con trío, nueva en el catálogo.
- Compás: 3/4 a uno, distinto de las tres.
- Recurso firma: el canon no está en las tres (sí en «El camino alto», 13-12, en violín: aquí va en
  el violonchelo y como capa añadida del regreso del scherzo).
- Clímax: el del Rondó fue textural (unísono en octavas); el de la Csárdás, el lassú aumentado; el de
  la Tarantela, rítmico. Aquí: **armónico** (ver `plan.toml`).
