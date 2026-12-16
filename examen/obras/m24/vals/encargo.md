# Encargo: Vals en la menor «La carta» (examen m24, encargo `vals`)

> F0. Lo que pidió el encargo y lo que se decidió (por azar o por criterio). Una línea por campo.

| Campo | Valor | Origen |
|---|---|---|
| Plantilla instrumental | violín y piano (`violin-piano`) | encargo |
| Estilo | romántico, de salón de concierto | encargo |
| Carácter / tipo | vals (Tempo di valse); paquete `rapido.md` (♩ = 144, vals) | encargo; SKILL.md («vals» → rápido) |
| Tonalidad | la menor; B en do mayor | encargo |
| Compás | 3/4, sin anacrusa | encargo |
| Tempo | ♩ = 144 | encargo |
| Duración objetivo | 48 c. × 3 ÷ 144 = 1,0 min (`forma.compases`) | encargo (48 c.) |
| Forma | A (16) – B en do mayor (16) – A′ (16, acortado con una coda breve) | encargo |
| Imagen poética | «Una carta que no se llegó a enviar» | semilla §5, tirada 1 de 20 |
| Recurso firma | La melodía termina siempre en una nota «abierta» (la 3.ª o la 5.ª de la menor: Do o Mi) hasta la última vez, que llega a La | semilla §6, tirada 18 de 20 |
| Modo | autónomo | encargo (examen) |
| Versión del método | 2 (método 2.4 «canon»; `[obra] version_metodo = 2`) | skill |

## Petición literal del encargo

> Vals (Tempo di valse) para violín y piano, en la menor, 3/4, ♩ = 144, de 40 a 48 compases. Forma A–B–A′: A de
> 16 c., B de 16 c. en do mayor, A′ de 16 c. (puede acortarse con una coda breve). El violín canta; el piano lleva el
> vals (bajo en el primer tiempo y acordes, o algo mejor). Estilo romántico, de salón de concierto.

## Semillas tiradas y descartadas

- Lo que fija el encargo (plantilla, tonalidad, compás, tempo, forma, longitud) no se sortea.
- Imagen (§5): `random.randint(1, 20)` → 1, «Una carta que no se llegó a enviar». Aceptada: casa con un tema que
  nunca cierra del todo.
- Recurso firma (§6): `random.randint(1, 20)` → 18, «melodía que termina siempre en una nota abierta, hasta la última
  vez». Aceptada: es la carta que no se termina; se cumple en la cadencia de A′.

## Comprobación contra el catálogo

- Últimas 3 obras de `obras/catalogo.md`: Scherzo del reloj (sol mayor, 3/4, scherzo), Vals del último baile (do
  menor, 3/4, vals por materiales; recurso: la puerta y el suspiro sobre bajo de lamento), Nocturno de las dos orillas
  (fa♯ menor, 6/8; clímax con napolitana en ff).
- El tipo (vals) y el compás coinciden con el Vals del último baile porque los fija el encargo. Se evita su firma: ni
  suspiro blanca–negra ni bajo de lamento cromático en A, ni puerta iv–N6–V; el violín no marca el vals en pizzicato.
- Tonalidad (la menor) y recurso firma, distintos. Tipo de clímax: rítmico (hemiolia con la cima tenida y el bajo que
  sube), distinto del armónico del Nocturno (`clim.tipo`).
