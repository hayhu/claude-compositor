# Encargo: Romanza «En vela»

> F0. Lo que pidió el usuario y lo que se decidió (por azar o por criterio). Una línea por campo.

| Campo | Valor | Origen |
|---|---|---|
| Plantilla instrumental | violin-piano | semilla (2 de 2 entre las preferidas: vc o vn + piano) |
| Estilo | romántico | perfil de gusto (preferencia declarada) |
| Carácter / tipo | Romanza (canto amplio, ternura) | semilla §1 → 3 (tras descartar 10) |
| Tonalidad | la menor | semilla §2 → 3 (tras descartar 7, 6 y 6) |
| Compás | 3/4 | semilla §3 → 6 (salió en tres tiradas seguidas; aceptado a la tercera) |
| Tempo | *Andante*, ♩ = 72 | criterio (romanza: *Andante*, ♩ 66–80) |
| Duración objetivo | ≈ 2:05 | perfil de gusto (2–3 min) y encargo de H6 (mejor hacia 2 min) |
| Forma | Binaria redondeada: A A (repetición escrita y variada) · B A' + coda | semilla §4 → 10 |
| Imagen poética | Insomnio: pensamientos que giran | semilla §5 → 10 |
| Recurso firma | Pedal de dominante muy prolongado antes del regreso del tema | semilla §6 → 2 |
| Modo | autónomo | encargo de H6: el usuario no debe oír nada antes de la escucha a ciegas |

## Petición literal del usuario

> «si, empieza el H6». Para H6 hacen falta 3 o 4 obras con la skill frente a la línea base,
> escuchadas a ciegas: esta es la obra 3.

## Semillas tiradas y descartadas

Tiradas con `random.SystemRandom` el 13-12-2026, en el orden de dependencias de `semillas.md`:
- plantilla 2 → violín y piano: aceptada.
- carácter 10 → intermezzo: **descartado**, es el carácter de «Primera luz».
- tonalidad 7 → re mayor: **descartada**. La obra 2 (Lamento) está en re menor y termina en
  re mayor.
- compás 6 → 3/4: descartado en la primera tirada para no repetir el de «Primera luz».
- carácter 3 → romanza: aceptado. No fija compás ni modo.
- tonalidad 6 → si menor, dos veces: **descartada** (es la de «Primera luz»).
- compás 5 → 3/4: descartado otra vez por el mismo motivo.
- tonalidad 3 → la menor: aceptada (violín excelente; La y Mi al aire).
- compás 6 → 3/4: **aceptado** a la tercera. La regla del catálogo no prohíbe repetir el
  compás, y el azar insiste. Además, la Canción de la línea base (lb02) también es para violín y
  piano, en la menor y en 3/4: la comparación a ciegas tendrá una pareja exacta.
- forma 10 → binaria redondeada: aceptada (nueva en el catálogo).
- imagen 10 → insomnio, pensamientos que giran: aceptada. Pide un motivo que gire sobre sí mismo
  (bordadura, grupeto) y una idea que vuelve aunque no se la llame.
- recurso firma 2 → pedal de dominante muy prolongado antes del regreso del tema: aceptado. Es la
  noche que no acaba: el Mi grave se queda mientras todo gira encima.

## Comprobación contra el catálogo

- «Primera luz»: si menor, 3/4, arco, plagal iv–I. Lamento «El camino alto»: re menor, 6/8,
  a a' b a'', canon. Esta obra: la menor, 3/4, binaria redondeada, pedal de dominante. No se
  repiten tonalidad, forma ni recurso firma. El 3/4 se repite con la obra 1; está anotado arriba.
