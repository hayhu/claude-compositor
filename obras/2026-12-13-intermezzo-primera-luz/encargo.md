# Encargo: Intermezzo «Primera luz»

> F0. Lo que pidió el usuario y lo que se decidió (por azar o por criterio). Una línea por campo.

| Campo | Valor | Origen |
|---|---|---|
| Plantilla instrumental | violonchelo-piano | semilla (1 de 2 entre las preferidas: vc o vn + piano) |
| Estilo | romántico | perfil de gusto (preferencia declarada) |
| Carácter / tipo | Intermezzo (íntimo, armonía rica) | semilla §1 → 10 |
| Tonalidad | si menor → final en si mayor | semilla §2 → 6; el final en mayor, por criterio (ver recurso firma) |
| Compás | 3/4 | semilla §3 → 7 |
| Tempo | *Andante con moto*, ♩ = 76 | criterio (intermezzo: *Andante – Allegretto*) |
| Duración objetivo | ≈ 2:45 | perfil de gusto (2–3 min) |
| Forma | Arco: A B C B' A' (+ introducción y coda) | semilla §4 → 7 |
| Imagen poética | La primera luz después de una enfermedad | semilla §5 → 17 |
| Recurso firma | iv–I plagal prestado en el final (mi menor → si mayor) | semilla §6 → 19 |
| Modo | colaborativo | perfil de gusto |

## Petición literal del usuario

> «Sí, fusiona y empieza» (primera obra con la skill; encargo abierto).

## Semillas tiradas y descartadas

Tiradas con `random.SystemRandom` el 13-12-2026, todas en una llamada, en el orden de
dependencias de `semillas.md`:
- plantilla 1 → violonchelo-piano: aceptada.
- carácter 10 → intermezzo: aceptado. No fija compás ni modo.
- tonalidad 6 → si menor: aceptada (cuerda excelente; el violonchelo tiene Si y Fa♯ cómodos).
- compás 7 → 3/4: aceptado.
- forma 7 → arco: aceptada. `semillas.md` sugiere ABA breve para el intermezzo, pero no es una
  dependencia. El arco sirve a la imagen: de la penumbra (A) a la luz (C) y de vuelta,
  transformado (A').
- imagen 17 → primera luz después de una enfermedad: aceptada.
- recurso firma 19 → iv–I plagal prestado, «en tonalidad mayor». Choca con si menor, pero se
  resuelve **terminando en si mayor**: A' vuelve en si mayor y la coda cierra con mi menor →
  si mayor. Es justo lo que pide la imagen (la luz llega al final), así que se acepta.

## Comprobación contra el catálogo

- El catálogo está vacío: es la primera obra. No hay repeticiones posibles.
