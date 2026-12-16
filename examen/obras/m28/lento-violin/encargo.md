# Encargo: Romanza «Tras la tormenta» (Andante cantabile en mi♭ mayor)

> F0. Lo que pidió el encargo y lo que se decidió (por azar o por criterio). Una línea por campo.
> Examen fijo, versión **m28**, encargo `lento-violin` (`examen/encargos.toml`). Modo autónomo.

| Campo | Valor | Origen |
|---|---|---|
| Plantilla instrumental | violín y piano (`violin-piano`) | encargo |
| Estilo | romántico | encargo |
| Carácter / tipo | romanza, Andante cantabile (lento: paquete `references/paquetes/lento.md`) | encargo |
| Tonalidad | mi♭ mayor | encargo |
| Compás | 4/4 | encargo |
| Tempo | ♩ = 66 | encargo |
| Duración objetivo | 36 c. (32 + 4 de extensión cadencial y coda) → 36 × 4 ÷ 66 = 2,2 min | encargo (32–36 c.) y criterio |
| Forma | canción a (8) – a′ (8) – b (8) – a″ (8) + coda de 4 (la cadencia rota del final de a″ la pide) | encargo; la coda, criterio |
| Cima | en a″ (c. 30, ~83 %), con la coda que la descarga | encargo («en b o en a″») y `clim.sitio` |
| Imagen poética | «Una tormenta que se aleja» | semilla §5, tirada 4 |
| Recurso firma | iv–I plagal prestado en el final (en tonalidad mayor) | semilla §6, tirada 19 |
| Modo | autónomo | encargo del examen |
| Versión del método | 2 (`[obra] version_metodo = 2`; método 2.4 «canon»), nota «m28» | skill |

## Petición literal del usuario

> Andante cantabile (romanza) para violín y piano, en mi♭ mayor, 4/4, ♩ = 66, de 32 a 36 compases. Forma de
> canción a–a′–b–a″ (8 + 8 + 8 + 8 c.), con la cima en b o en a″ y cierre en la tónica. El violín canta; el piano
> acompaña con una voz interior viva. Estilo romántico.

## Semillas tiradas y descartadas

- Carácter, tonalidad, compás, forma: fijados por el encargo; no se tiran (`semillas.md`, orden y dependencias).
- Imagen (§5, `randint(1, 20)`) → **4, «Una tormenta que se aleja»** → aceptada. Encaja con una romanza: el canto
  es el aire limpio después de la lluvia; el trueno lejano es una nota extraña (la promesa) que vuelve en b y en
  la cima, y se disuelve en la coda.
- Recurso firma (§6, `randint(1, 20)`) → **19, «iv–I plagal prestado en el final (en tonalidad mayor)»** →
  aceptada. Hace de la promesa (el Do♭, 3.ª del iv prestado) el último trueno, que se resuelve en Si♭ sobre el
  pedal de tónica.
- Tirada de reserva (por si había que descartar alguna) → 5; no se usó.

## Comprobación contra el catálogo

- Últimas 3 obras de `obras/catalogo.md`: Scherzo del reloj (sol mayor, 3/4, scherzo y trío, canon), Vals del
  último baile (do menor, 3/4, vals por materiales, promesa Mi♮), Nocturno de las dos orillas (fa♯ menor, 6/8,
  napolitana en el clímax, recitativo).
- No se repite tonalidad (mi♭ mayor es nueva en el catálogo), ni compás (4/4 lento), ni forma (canción a a′ b a″
  solo la tuvo «El camino alto», que no está entre las 3 últimas), ni recurso firma (el plagal iv–I lo usó
  «Primera luz», la primera obra, no las 3 últimas).
- Tipo de clímax (`clim.tipo`): el del Nocturno fue armónico (napolitana en ff). Aquí, **de registro**: la cima
  nueva del violín (Do♭6, una 3.ª menor sobre el techo del tema) con el color firma (♭VI) debajo.
- Carácter: lento → paquete `references/paquetes/lento.md`, leído entero antes de F2.
