# Encargo: Nocturno en re menor («Sombras junto al fuego»), examen m29 · `lento-chelo`

> F0. Lo que pidió el encargo fijo del examen y lo que se decidió (por azar o por criterio). Una línea por campo.

| Campo | Valor | Origen |
|---|---|---|
| Plantilla instrumental | violonchelo-piano | encargo (fijo) |
| Estilo | romántico | encargo (fijo) |
| Carácter / tipo | nocturno (lento cantabile) | semilla (1 de 2: nocturno / romanza) |
| Tonalidad | re menor; B en la relativa, fa mayor | encargo (re menor); semilla (1 de 2: relativa / subdominante) |
| Compás | 6/8 | encargo (fijo) |
| Tempo | ♩. = 50 (Lento cantabile) | encargo (fijo) |
| Duración objetivo | 44 c. ≈ 1 min 46 s (25 c. por minuto) | criterio, dentro de 36–44 |
| Forma | ternaria breve: introducción de 2 c. · A 16 (período 8 + 8) · B 9 + retransición 3 (12) · A′ 10 con el clímax · coda 4 | encargo (A 16, B ~12, A′ que cierra en la tónica, intro ≤ 2) y criterio |
| Imagen poética | «Danza de sombras a la luz de una hoguera» (semillas §5, n.º 16) | semilla (2.ª tirada; la 1.ª, descartada) |
| Recurso firma | Hemiolia en todas las cadencias principales (semillas §6, n.º 7) | semilla (2.ª tirada; la 1.ª, descartada) |
| Modo | autónomo | encargo del examen |
| Versión del método | 2 (dúo primero; `[obra] version_metodo = 2`), con la nota «m29» | encargo del examen |

## Petición literal del encargo

> Lento cantabile (nocturno o romanza) para violonchelo y piano, en re menor, 6/8, ♩. = 50, de 36 a 44 compases.
> Forma ternaria breve: A de 16 c., B de unos 12 c. en la relativa o en la subdominante, y A′ variado que cierra en
> la tónica. El violonchelo canta; el piano acompaña y dialoga. Estilo romántico. Sin introducción de más de 2
> compases.

Además (m29): las cinco propuestas de concepción P1–P5 de `docs/investigacion/defectos-recurrentes-g1.md` §4; P2
manda sobre `mel.contracanto` en la B.

## Semillas tiradas y descartadas

Una sola llamada a `random.randint` (16-12-2026):
- carácter (1 nocturno, 2 romanza) → **1, nocturno**: aceptada.
- tonalidad de B (1 relativa, 2 subdominante) → **1, fa mayor**: aceptada.
- imagen (1–20) → **10, «Insomnio: pensamientos que giran»**: descartada. Es la imagen del plan modelo
  (`artefactos/plan-lento.toml`, también un nocturno en re menor): con el mismo carácter, la misma tonalidad y la
  misma imagen, el plan tiraría hacia la plantilla.
- imagen, 2.ª tirada → **16, «Danza de sombras a la luz de una hoguera»**: aceptada. El 6/8 lento es el balanceo de
  las sombras; la B, las sombras que bailan; el clímax, la llamarada; la coda, las brasas.
- recurso firma (1–20) → **19, iv–I plagal prestado en el final (en mayor)**: descartada; la obra está en menor y
  cierra en menor.
- recurso firma, 2.ª tirada → **7, hemiolia en todas las cadencias principales**: aceptada. En 6/8 es el
  reagrupamiento de un compás en tres negras (3/4 dentro del 6/8): la cadencia tiene su propia figura (P3) y la
  figura del piano llega a ella reagrupándose, sin pasar a blancas (P1).

## Comprobación contra el catálogo

- Últimas 3 obras de `obras/catalogo.md`: Scherzo del reloj (sol mayor, 3/4, canon), Vals del último baile (do menor,
  3/4, la puerta iv–N6–V), Nocturno de las dos orillas (fa♯ menor, 6/8, napolitana en ff en el clímax, recitativo).
- La tonalidad (re menor) la fija el encargo; no coincide con las tres últimas. El 6/8 lento coincide con el
  Nocturno de las dos orillas: lo fija el encargo.
- Recurso firma nuevo (la hemiolia no está en el catálogo). El clímax no repetirá el tipo del Nocturno (armónico,
  napolitana): aquí será **textural, en cuña** (P4), con la 6.ª aumentada como color firma, no la napolitana.
- Carácter: lento → paquete `references/paquetes/lento.md`, leído entero.
