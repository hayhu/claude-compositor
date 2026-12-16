# Investigación: Campanas en la nieve (gavota con musette, examen neoclasico, m29)

> F1. Qué técnicas concretas usamos y de dónde vienen. Se describen técnicas; **no** se copian temas ni pasajes. Las
> referencias del examen no se han abierto ni usado: los modelos de técnica salen solo de lo que cita la skill
> (`references/lecturas/`, `references/adn/`, `references/estilos/neoclasico.md`), que el examen garantiza fuera de
> sus referencias (`examen/README.md`).

## Perfil de estilo leído

`references/estilos/neoclasico.md` (entero) y el paquete `references/paquetes/rapido.md` (♩ = 104: «rápido» para el
analizador). Rasgos que aplican:
- **la danza es el suelo**: 4/4 con anacrusa de medio compás, forma binaria, cadencias reconocibles; el lenguaje
  nuevo se oye contra ese suelo (§1);
- **pocos colores, fijos** (`arm.neo-color`): un solo color cromático, el ♭6̂ (Si♭), que vuelve como ♭VI (c. 6, 14),
  como nota equivocada en la musette (c. 22), como campana de la retransición (c. 25) y en el iv del final (c. 33);
  las 7.as de color van cifradas (IV7, V7/IV, V9, ♭II7);
- **la cadencia torcida** (`cad.neo-torcida`): ♭II7 por V7 al cerrar la gavota (c. 15–16) y la obra (c. 32–33); las
  interiores, limpias (semicadencia del c. 8, V7–I de la musette en el c. 24): 2 de 6;
- **nota equivocada que se corrige** (`arm.neo-desvio`): el Si♭–Si del piano en el c. 22 y el Fa♮ mixolidio del
  violín sobre el bordón en el c. 19, que baja por grado;
- **sequedad**: dos voces en el piano más el violín (tres voces reales), picados y tenutos, sin pedal salvo el bordón,
  dinámica en terrazas (mf / eco p / p dolce / f solo en el clímax), sin *rubato*: rit. solo en c. 33–34
  (`tempo.neo-sin-rubato`).

## Obra real de andamio (`obra-completa.md` §1)

- **Obra:** Prokófiev, *Sinfonía clásica* op. 25, III (Gavotta: Non troppo allegro). Citada en `adn/prokofiev.md`
  como modelo de técnica de la gavota neoclásica; no está en el corpus, así que se describe de memoria y solo en
  forma y proporciones (sin notas). Es orquestal: sirve como esqueleto, no como textura.
- **Esqueleto:** gavota en re mayor (8 + 8 con su repetición) – trío de tipo musette sobre un bordón (en sol, la
  subdominante, unos 8–12 c.) – gavota abreviada; obra muy corta (~1 min 30 s), con el trío como sección más
  tranquila y la vuelta casi literal.
- **Mapa de repeticiones:** la gavota vuelve literal en la melodía; lo que cambia en la vuelta es la instrumentación
  y el cierre. El desvío armónico (la tonalidad que salta un semitono o una 3.ª en mitad de la frase y vuelve
  enseguida) es el procedimiento central, no un color suelto.
- **Su bajo:** bajo caminante en negras en la gavota (`neoclasico.md` §5: «el bajo en negras que camina, en la
  gavota»); bordón de tónica y 5.ª en el trío, que se queda mientras la voz interior se mueve (`bajo.quietud`).

Lecturas de técnica que completan el andamio:
- `lecturas/bach-bwv1006-gavota.md`: la anacrusa de dos negras como firma de la danza; la 7.ª de la dominante tenida
  en blanca en tiempo fuerte (c. 2); «el final contiene el comienzo»;
- `lecturas/chaikovski-op39-16.md`: musette sobre un bordón de 6 c. con i / iv6/4 que alternan en la voz interior;
  la dominante guardada para la cadencia;
- `adn/prokofiev.md`: el desvío y la vuelta; la cadencia que se tuerce.

## Tres rasgos técnicos que emularemos

| # | Rasgo (concreto y aplicable) | Referencia de técnica | Dónde se aplicará |
|---|---|---|---|
| 1 | **El bajo** (rasgo del bajo): bordón de tónica y 5.ª (Sol2–Re3) tenido 4–6 c. mientras la voz interior alterna I y IV6/4 encima; el bordón se rompe solo para la cuña del clímax | Chaikovski op. 39/16, c. 1–6 (`bajo.neo-bordon`) | musette, c. 17–22; la ruptura en c. 23–24 |
| 2 | La 7.ª tenida en blanca en tiempo fuerte (la nota del tema se queda mientras el bajo cambia debajo y la convierte en 7.ª del acorde) | Bach BWV 1006, Gavota, c. 2 | c. 3, 11, 29 (Sol5 sobre V6/5); c. 1, 9 (Fa♯5 como 7.ª del IV7) |
| 3 | La cadencia torcida por semitono: ♭II7 en lugar de V7, con la 7.ª que sube a la tónica; y la nota equivocada en la voz interior | Satie, *Tyrolienne turque* (vía `neoclasico.md` §2–§3) | c. 15–16 y 32–33; el Fa♮ y el Si♭ de la musette (c. 19, 22) |

## Búsquedas adicionales

- ¿Musette en re menor o en sol mayor? → `neoclasico.md` §7 (musette «en el otro modo o en la subdominante») y la
  semilla (el plagal iv–I con Si♭ en el final) → sol mayor: el Si♭ queda como sombra, no como región, y el bordón
  cae en las cuerdas al aire del violín (ver `encargo.md`).
- ¿Dónde va el clímax en una gavota con trío? → paquete rápido, F2 («en lo lírico, hacia el final de B o el
  principio de A′») → final de la musette (c. 23), textural (`clim.tipo`: el último del catálogo fue armónico).

## Errores frecuentes que vigilar en esta obra

- De `memoria/errores-frecuentes.md`: el bajo clavado o en rejilla (aquí el bordón es la única pedal y se declara);
  el regreso sin una capa cambiada (A′ con dúo nuevo, P5); el piano de fórmula (la m.d. con una voz propia);
  la cima gastada en el tema (Si5 en el tema; Mi6 reservado al c. 23).
- De `memoria/perfil-gusto.md`: nada «de organillo»; temas que se recuerdan (la célula de campana); el piano socio.
- Del estilo (`neoclasico.md` §8): la disonancia al azar (un solo color, el Si♭); todo torcido (2 de 6 cadencias);
  el romanticismo infiltrado (sin reguladores de oleada, sin pedal, sin octavas de clímax en la m.d.).
