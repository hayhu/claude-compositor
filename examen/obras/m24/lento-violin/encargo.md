# Encargo: Andante cantabile en mi♭ (examen fijo, encargo `lento-violin`, versión `m24`)

> F0. Lo que pidió el encargo y lo que se decidió. Una línea por campo.

| Campo | Valor | Origen |
|---|---|---|
| Plantilla instrumental | violin-piano | encargo (fijo) |
| Estilo | romántico | encargo (fijo) |
| Carácter / tipo | Andante cantabile (romanza); carácter «lento» del método (♩ = 66 < 100) | encargo (fijo) |
| Tonalidad | mi♭ mayor | encargo (fijo) |
| Compás | 4/4 | encargo (fijo) |
| Tempo | ♩ = 66 | encargo (fijo) |
| Duración objetivo | 34 c. (32–36) ≈ 2,1 min | encargo; los 2 c. de más son la coda breve plagal tras la CAP (criterio, `forma.final`) |
| Forma | a (8) – a′ (8) – b (8: 6 + retransición de 2) – a″ (8) + coda de 2; cierre en la tónica | encargo (fijo); la coda, criterio |
| Imagen poética | «Niebla que se levanta sobre un río al amanecer» | semilla §5 (tirada 2) |
| Recurso firma | La melodía termina siempre en una nota «abierta» (3.ª o 5.ª), hasta la última vez | semilla §6 (tirada 18) |
| Modo | autónomo | encargo (examen) |
| Versión del método | 2 (método 2.4 «canon»; `[obra] version_metodo = 2`) | método |

## Petición literal del encargo

> Andante cantabile (romanza) para violín y piano, en mi♭ mayor, 4/4, ♩ = 66, de 32 a 36 compases. Forma de
> canción a–a′–b–a″ (8 + 8 + 8 + 8 c.), con la cima en b o en a″ y cierre en la tónica. El violín canta; el piano
> acompaña con una voz interior viva. Estilo romántico.

## Semillas tiradas y descartadas

Solo se tiran la imagen y el recurso firma: lo demás lo fija el encargo.
- `random.randint(1,20)` ×4 → [10, 16, 2, 18]: imagen 2 y recurso 18 para esta obra; imagen 10 y recurso 16 para
  el encargo hermano `lento-chelo` (que después descartó la 10 y volvió a tirar).
- Imagen 2 («Niebla que se levanta sobre un río al amanecer») → aceptada: la niebla que se aclara pide notas que no
  cierran hasta el final, y encaja con el recurso.
- Recurso 18 («Melodía que termina siempre en una nota abierta, hasta la última vez») → aceptado: en una forma de
  canción con cuatro finales de frase, el recurso da sentido a la vuelta de a″ (la única que cierra en 1̂).

## Comprobación contra el catálogo

- Últimas 3 obras de `obras/catalogo.md`: Scherzo del reloj (sol mayor), Vals del último baile (do menor), Nocturno
  de las dos orillas (fa♯ menor, 6/8). Ninguna en mi♭ mayor ni en forma de canción; el recurso (finales abiertos) no
  se ha usado. Clímax del Nocturno: armónico con la napolitana; aquí, textural (el violín en la cuerda Sol bajo el
  tema del piano), con la napolitana de la B como color de un acorde, no como tipo.
- Carácter: lento → `references/paquetes/lento.md`, leído entero antes de F2.
