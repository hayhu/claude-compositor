# Encargo: Lento cantabile en re menor (examen fijo, encargo `lento-chelo`, versión `m24`)

> F0. Lo que pidió el encargo y lo que se decidió. Una línea por campo.

| Campo | Valor | Origen |
|---|---|---|
| Plantilla instrumental | violonchelo-piano | encargo (fijo) |
| Estilo | romántico | encargo (fijo) |
| Carácter / tipo | lento cantabile (nocturno o romanza); carácter «lento» del método | encargo (fijo) |
| Tonalidad | re menor | encargo (fijo) |
| Compás | 6/8 | encargo (fijo) |
| Tempo | ♩. = 50 | encargo (fijo) |
| Duración objetivo | 42 c. (36–44) ≈ 1,7 min | encargo (40, de 36 a 44) y criterio (forma.compases) |
| Forma | A (16) – B en la relativa (12, con el clímax y la retransición) – A′ variado (12, con coda breve) que cierra en la tónica; introducción de 2 c. | encargo (fijo); reparto por criterio |
| Imagen poética | «Un recuerdo feliz visto desde la tristeza» | semilla §5 (tirada 9) |
| Recurso firma | Cadencia rota que lleva al clímax | semilla §6 (tirada 16) |
| Modo | autónomo | encargo (examen) |
| Versión del método | 2 (método 2.4 «canon»; `[obra] version_metodo = 2`) | método |

## Petición literal del encargo

> Lento cantabile (nocturno o romanza) para violonchelo y piano, en re menor, 6/8, ♩. = 50, de 36 a 44 compases.
> Forma ternaria breve: A de 16 c., B de unos 12 c. en la relativa o en la subdominante, y A′ variado que cierra en la
> tónica. El violonchelo canta; el piano acompaña y dialoga. Estilo romántico. Sin introducción de más de 2 compases.

## Semillas tiradas y descartadas

Solo se tiran la imagen y el recurso firma: lo demás lo fija el encargo.
- `random.randint(1,20)` ×4 → [10, 16, 2, 18]: imagen 10 para esta obra y recurso 16; imagen 2 y recurso 18 para el
  encargo hermano `lento-violin`.
- Imagen 10 («Insomnio: pensamientos que giran») → **descartada**: es la del plan modelo `plan-lento.toml`, y su
  narrativa arrastraría la del modelo.
- Nueva tirada → 2 → descartada (es la imagen de `lento-violin`, compuesta a la vez). Nueva tirada → 2 → descartada
  por lo mismo. Nueva tirada → **9** («Un recuerdo feliz visto desde la tristeza») → aceptada.
- Recurso 16 («Cadencia rota que lleva al clímax») → aceptado.

## Comprobación contra el catálogo

- Últimas 3 obras de `obras/catalogo.md`: Scherzo del reloj (sol mayor, scherzo), Vals del último baile (do menor,
  vals por materiales), Nocturno de las dos orillas (fa♯ menor, 6/8, nocturno-barcarola; clímax armónico con la N6;
  recurso: el recitativo).
- Tonalidad, compás y forma los fija el encargo; coincide con el Nocturno en 6/8 y en lo lento. Se evita lo que sí
  es elegible: el recurso firma (cadencia rota, no recitativo), el color firma del clímax (sexta aumentada, no N6) y
  el tipo de clímax (de ruptura, no armónico con la napolitana). La B va en la relativa mayor, como en el Nocturno
  (el encargo da a elegir entre la relativa y la subdominante): la relativa es la que pide la imagen (el recuerdo
  feliz).
- Carácter: lento → `references/paquetes/lento.md`, leído entero antes de F2.
