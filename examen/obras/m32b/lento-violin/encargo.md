# Encargo: Romanza «Mar en calma» (Andante cantabile para violín y piano)

> F0. Lo que pidió el encargo del examen y lo que se decidió (por azar o por criterio). Una línea por campo.

| Campo | Valor | Origen |
|---|---|---|
| Plantilla instrumental | violin-piano | encargo `lento-violin` (examen fijo) |
| Estilo | romántico | encargo |
| Carácter / tipo | Andante cantabile, romanza (lento: ♩ < 100) | encargo |
| Tonalidad | mi♭ mayor | encargo |
| Compás | 4/4 | encargo |
| Tempo | ♩ = 66 | encargo |
| Duración objetivo | 34 c. × 4 ÷ 66 ≈ 2,06 min | encargo (32–36 c.); 34 por la extensión cadencial de a″ (P3) |
| Forma | canción a–a′–b–a″ (8 + 8 + 8 + 8, a″ con 2 c. de extensión cadencial: cadencia evitada y «one more time») | encargo; la extensión, criterio (P3, `forma.asimetria`) |
| Imagen poética | «El mar en calma tras un naufragio» | semilla §5 (13) |
| Recurso firma | Pedal de dominante muy prolongado antes del regreso del tema (el clímax llega a él) | semilla §6 (2), tras descartar la 15 |
| Modo | autónomo | encargo del examen |
| Versión del método | 2 (`version_metodo = 2`; método 2.4 + propuestas P1–P5; nota «m29») | encargo |

## Petición literal del encargo

> Andante cantabile (romanza) para violín y piano, en mi♭ mayor, 4/4, ♩ = 66, de 32 a 36 compases. Forma de
> canción a–a′–b–a″ (8 + 8 + 8 + 8 c.), con la cima en b o en a″ y cierre en la tónica. El violín canta; el piano
> acompaña con una voz interior viva. Estilo romántico.

Añadido de m29: aplicar P1–P5 de `docs/investigacion/defectos-recurrentes-g1.md` §4; P2 manda sobre `mel.contracanto`.

## Semillas tiradas y descartadas

- Carácter, tonalidad, compás y forma: fijados por el encargo (no se tiran).
- Imagen (§5, 1–20) → 13, «El mar en calma tras un naufragio» → aceptada: consuelo después de la tormenta; la b
  es el recuerdo de la tormenta.
- Recurso firma (§6, 1–20) → 15, «Recitativo libre de la cuerda como puente» → **descartada**: el Nocturno de las dos
  orillas (una de las tres últimas del catálogo) usa el recitativo del violonchelo como bisagra, y un *senza misura*
  rompe el 8 + 8 + 8 + 8 fijo.
- Recurso firma, segunda tirada → 2, «Pedal de dominante muy prolongado antes del regreso del tema» → aceptada: cabe
  en la segunda mitad de la b (c. 21–24), es la «espera» de la imagen (el mar que se aquieta) y el andamio
  (Mendelssohn op. 85 n.º 1) hace lo mismo antes de su A′.

## Comprobación contra el catálogo

- Últimas 3 obras de `obras/catalogo.md`: Scherzo del reloj (sol mayor, 3/4, scherzo y trío; canon en el regreso),
  Vals del último baile (do menor, 3/4; la puerta iv–N6–V), Nocturno de las dos orillas (fa♯ menor, 6/8; Sol♮
  napolitano y recitativo).
- Tonalidad (mi♭ mayor), compás (4/4) y forma (canción a a′ b a″) no se repiten. El recurso firma (pedal de V) no es
  el de ninguna; el Nocturno tenía un A′ sobre pedal de V, pero no como recurso firma ni con el clímax llegando a él.
- Clímax: el Nocturno lo tuvo armónico (napolitana en ff en el regreso); aquí es **textural y armónico en la b**
  (sexta aumentada que abre el 6/4 sobre el pedal), no en el regreso (`clim.tipo`).
