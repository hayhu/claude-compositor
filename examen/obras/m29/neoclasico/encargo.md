# Encargo: Gavota neoclásica «Campanas en la nieve» (examen, neoclasico, m29)

> F0. Lo que pide el encargo fijo del examen y lo que se decidió (por azar o por criterio). Una línea por campo.

| Campo | Valor | Origen |
|---|---|---|
| Plantilla instrumental | violín y piano (`violin-piano`) | encargo fijo (`examen/encargos.toml`, id `neoclasico`) |
| Estilo | neoclásico (`references/estilos/neoclasico.md`) | encargo fijo |
| Carácter / tipo | gavota (Allegretto), danza de corte; carácter «moderado» del examen, «rápido» para el analizador (♩ ≥ 100): paquete `paquetes/rapido.md` | encargo fijo; el paquete, por `neoclasico.md` (cabecera) |
| Tonalidad | re mayor; musette en sol mayor | encargo fijo (re mayor; musette en re menor **o** sol mayor: elegido sol mayor por criterio, ver abajo) |
| Compás | 4/4 con anacrusa de medio compás | encargo fijo |
| Tempo | ♩ = 104, sin rubato (`tempo.neo-sin-rubato`) | encargo fijo |
| Duración objetivo | 34 c. + anacrusa ≈ 1 min 20 s | encargo (32–36 c.) |
| Forma | gavota 16 (8 + repetición escrita con un cambio) – musette 10 en sol mayor (4 + 4 + 2 de retransición) – gavota abreviada 8 | encargo fijo (16 – 8–12 – 8) |
| Imagen poética | «Campanas lejanas en la nieve» (semillas §5, n.º 8) | semilla (2.ª tirada) |
| Recurso firma | «iv–I plagal prestado en el final (en tonalidad mayor)» (semillas §6, n.º 19) | semilla (2.ª tirada) |
| Modo | autónomo | encargo del examen |
| Versión del método | 2 (`version_metodo = 2`; método 2.4 con P1–P5, m29) | encargo del examen |

## Petición literal del encargo

> Gavota neoclásica (Allegretto) para violín y piano, en re mayor, 4/4 con anacrusa de medio compás, ♩ = 104, de
> 32 a 36 compases. Gavota de 16 c., una musette o segunda gavota de 8 a 12 c. (en re menor o en sol mayor) y la
> gavota abreviada (8 c.). Neoclásica: la danza barroca con armonía del siglo XX (desvíos por semitono, séptimas y
> novenas sin resolver, cadencias que se tuercen y vuelven), texturas secas y claras, sin rubato romántico.

## Semillas tiradas y descartadas

`python -c "import random; print(random.randint(1, 20), random.randint(1, 20))"` (imagen, recurso firma). El
carácter, la tonalidad, el compás y la forma los fija el encargo: no se tiran.

- 1.ª tirada → imagen 15 «Un reloj que se detiene» → **descartada**: el Scherzo del reloj, una de las tres últimas
  obras del catálogo, ya es un reloj (y una gavota mecánica repetiría su idea).
- 1.ª tirada → recurso 14 «Cambio de compás en B (de 4/4 a 3/4) con el mismo motivo» → **descartada**: el encargo
  fija la musette en el pie de la gavota y `neoclasico.md` §4 pide «el pie de la danza, exacto»; una musette en 3/4
  sería un minueto.
- 2.ª tirada → imagen 8 «Campanas lejanas en la nieve» → **aceptada**: el bordón de la musette es la campana; la
  sequedad neoclásica, el frío.
- 2.ª tirada → recurso 19 «iv–I plagal prestado en el final» → **aceptada**: el iv de re mayor es sol menor, con el
  Si♭; el Si♭ (♭6̂) será la promesa de la obra (la «nota equivocada» que vuelve) y el plagal final la resuelve.

## Decisión de criterio: musette en sol mayor

- En sol mayor el bordón Sol–Re cae en las cuerdas al aire del violín (Sol3, Re4) y en la subdominante de la
  gavota, como la musette clásica sobre la tónica de la subdominante (`neoclasico.md` §7).
- Re menor robaría al final su color: el Si♭ prestado del plagal (recurso firma) ya sería el de la sección central.
  En sol mayor, el Si♭ aparece como sombra (sol menor, la campana apagada por la nieve) y no como región.

## Comprobación contra el catálogo

- Últimas 3 obras de `obras/catalogo.md`: Scherzo del reloj (sol mayor, 3/4, scherzo y trío, canon en el regreso),
  Vals del último baile (do menor, 3/4, vals por materiales), Nocturno de las dos orillas (fa♯ menor, 6/8,
  nocturno-barcarola; clímax en la napolitana *ff*).
- No se repite tonalidad (re mayor), compás (4/4), forma (gavota–musette–gavota) ni recurso firma (plagal iv–I).
  El clímax no será armónico como el del Nocturno (`clim.tipo`): será **textural** (el repique de la musette).
