# Encargo: Lamento «El camino alto»

> F0. Lo que pidió el usuario y lo que se decidió (por azar o por criterio). Una línea por campo.

| Campo | Valor | Origen |
|---|---|---|
| Plantilla instrumental | violin-piano | encargo de H6 (la obra 1 fue con violonchelo; la línea base tiene una de cada) |
| Estilo | romántico | perfil de gusto (preferencia declarada) |
| Carácter / tipo | Lamento (*Lento*, bajo de lamento, dolor contenido) | semilla §1 → 12 (tras descartar 5) |
| Tonalidad | re menor | semilla §2 → 1 (tras descartar 6 y 6) |
| Compás | 6/8 | semilla §3 → 9 |
| Tempo | *Lento*, ♪. = 40 (negra con puntillo) | criterio: lamento en 6/8, a dos pulsos lentos, como una siciliana grave |
| Duración objetivo | ≈ 2:10 | perfil de gusto (2–3 min) y encargo de H6 (mejor hacia 2 min) |
| Forma | Ternaria pequeña a a' b a'' (+ breve introducción y coda) | semilla §4 → 6 |
| Imagen poética | Un camino que sube hasta una cima y se abre al paisaje | semilla §5 → 20 |
| Recurso firma | Canon entre la cuerda y el piano en el regreso del tema | semilla §6 → 4 |
| Modo | autónomo | encargo de H6: el usuario no debe oír nada antes de la escucha a ciegas |

## Petición literal del usuario

> «si, empieza el H6». Para H6 hacen falta 3 o 4 obras con la skill frente a la línea base,
> escuchadas a ciegas: esta es la obra 2.

## Semillas tiradas y descartadas

Tiradas con `random.SystemRandom` el 13-12-2026, en el orden de dependencias de `semillas.md`:
- carácter 5 → vals lento: **descartado**. Fija 3/4, y la obra anterior («Primera luz») ya
  está en 3/4 con un aire de danza lenta; el encargo pide no repetirla.
- tonalidad 6 → si menor: **descartada** (es la de «Primera luz»).
- carácter 12 → marcha fúnebre / *lamento*: aceptado. Fija modo menor. Se elige el *lamento*,
  no la marcha: encaja con un compás compuesto.
- tonalidad 6 → si menor otra vez: **descartada**.
- tonalidad 1 → re menor: aceptada (violín excelente; Re y La al aire). Coincide con la
  Elegía de la línea base (lb01), pero esta no está en el catálogo. Además, la comparación a
  ciegas es más justa con la misma tonalidad.
- compás 9 → 6/8: aceptado. Un lamento en 6/8 lento tiene tradición (el *lamento* siciliano).
- forma 6 → ternaria pequeña a a' b a'': aceptada.
- imagen 20 → un camino que sube hasta una cima: aceptada. Da la dirección del lamento: no se
  queda en el dolor, sube, y en la cima el paisaje se abre (re mayor o una región luminosa).
- recurso firma 4 → canon entre la cuerda y el piano en el regreso del tema: aceptado; va en a''.

## Comprobación contra el catálogo

- «Primera luz»: si menor, 3/4, arco, plagal iv–I. Esta obra: re menor, 6/8, a a' b a'', canon.
  No se repite tonalidad, forma, compás ni recurso firma.
