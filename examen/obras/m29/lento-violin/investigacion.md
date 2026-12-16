# Investigación: Romanza «Mar en calma»

> F1. Qué técnicas concretas vamos a usar y de dónde vienen. Se describen técnicas, **nunca** se copian temas ni
> pasajes de obras existentes.

## Perfil de estilo leído

- `references/estilos/romantico.md`: canto largo con la nota que se queda mientras la armonía cambia; iv y ♭VI
  prestados en mayor; la 6.ª aumentada para el momento culminante (una vez); cromatismo en las voces interiores, que
  se mueven por semitonos; pedales en la espera y en el final; diálogo real en el dúo (el tema pasa al piano y vuelve).
- `references/paquetes/lento.md` entero; P1–P5 de `docs/investigacion/defectos-recurrentes-g1.md` §4.

## Obra real de andamio (`proc.andamio`)

- **Mendelssohn, *Lied ohne Worte* op. 85 n.º 1** (fa mayor, 4/4, Andante espressivo, 50 c.; `repertorio/corpus/
  mendelssohn-op85-1.ly`). Mismo carácter (canción lenta en mayor, 4/4), mismo compás, otra tonalidad. Leída con
  `partitura_texto.py`; no se toma ni una nota.
- **Esqueleto**: intro de 1 c. · A c. 2–9 (8, termina en V) · A2 c. 10–17 (8: la misma melodía, armonía y figura,
  cambia la cadencia, que se va a la menor) · B c. 18–29 (12: secuencias en si♭ y re menor; c. 25–29, **cinco
  compases de pedal de dominante** con la melodía que gira en Sol4–La♭4–Do5) · A′ c. 30–39 (10, el tema en *f* sobre
  otro bajo; cima y *sfz* en c. 36, 72 %) · coda c. 40–50 (pedal de tónica, la cabeza liquidada, arpegio que sube y
  se apaga).
- **Mapa de repeticiones**: A2 = A con un solo cambio colocado en la meta (la cadencia). A′ vuelve con la melodía
  reconocible y **otro bajo** (entra sobre una 7.ª de dominante secundaria, no sobre la tónica). La coda liquida la
  cabeza. Unidades: 8, 8, 12, 10, 11.
- **Su bajo**: en A, la nota grave del arpegio de tresillos hace una línea (Fa–Fa–Sol–Do | Fa–Re–Re–Re–Si♭–Do), con
  notas repetidas en los pulsos; en la retransición se queda en Do cinco compases mientras se mueven la melodía y la
  figura; en la coda, pedal de Fa con el arpegio encima.
- **La m.d. cuando el canto pasa a la cuerda**: en el original la m.d. toca a la vez la melodía y los tresillos del
  centro (Do4–Fa4). En el dúo, el violín se lleva la melodía; la m.d. se queda con el **plano del medio** (la figura
  quebrada entre Si♭3 y Fa4, con notas tenidas), y le añadimos una voz propia que se mueve cuando el violín se queda
  (P1; `piano.voz-interior`).

## Tres rasgos técnicos que emularemos

| # | Rasgo (concreto y aplicable) | Referencia de técnica | Dónde se aplicará |
|---|---|---|---|
| 1 | **Pedal de dominante de 4 c. antes del regreso**, con la melodía que liquida la cabeza en giros alrededor del 5.º grado y la armonía que respira encima (6/4–5/3, vii°7/V–V), sin perder la figura | Mendelssohn op. 85/1, c. 25–29 | b, c. 21–24 (recurso firma) |
| 2 | **Del bajo**: la melodía literal del tema sobre un bajo nuevo que **sube por grados**, una nota por medio compás, en contrario con la línea que baja; la armonía sale de ese bajo (el canto dado de la armonía de escuela) | Dvořák op. 75/1 (bajo por grados bajo notas largas, `esquemas-de-frase.md` §4.3); el A′ de Mendelssohn op. 85/1 entra sobre otro bajo | a″, c. 25–30 (P5) |
| 3 | **La melodía en la voz superior de la m.d. con la figura dentro de la misma mano y el bajo en 8.as por grados**, mientras la cuerda contesta por miembros | Schumann op. 28/2, B (c. 17–20; `piano.md` §8, técnica 4) | b, c. 17–20 (P2, diálogo) |
| 4 | **La cumbre de cada figura de la m.d. es una nota que canta** y traza una línea propia (apoyaturas que resuelven) mientras la cuerda sostiene | Mozart K. 379, Adagio, c. 13–17 (`piano.md` §8, técnica 2) | a′ (la textura que cambia en la repetición inmediata) |
| 5 | **El dúo tenor–bajo en décimas bajo un halo** | Schumann op. 28/2, c. 1–8 (`piano.md` §8, técnica 1) | a (el plano del medio de P1) |

## Búsquedas adicionales

- P3 (oración): `esquemas-de-frase.md` §3 (Caplin: presentación 2 + 2, continuación que fragmenta 1 + 1 → ½ + ½ y
  acelera, cadencia con su figura); §4.3 (cadencia evitada y «one more time»).
- No hizo falta la web.

## Errores frecuentes que vigilar en esta obra

- De `memoria/errores-frecuentes.md`:
  - m.d. muda o que solo rellena (Nocturno: muda en 39 de 64 c.) → P1 y `piano.voz-interior` por sección;
  - B lento en notas iguales sobre acordes tenidos (coral) → P2: la cuerda canta en la b por miembros;
  - clímax «agudo y luego bajar» como fórmula; *ff* antes de la cima; descarga en un compás → P4 (abanico en cuña,
    predominante alargado, la figura sigue) y el pedal de 4 c. para descargar cantando;
  - Cad64 en cada cadencia (`cad.formula`) → dos como mucho: el clímax y el final;
  - acordes con 7.ª que suenan sin ella, sensible doblada, 7.ª que sube; 8.as melodía–bajo en un bajo cromático;
  - regreso calcado (bajo idéntico bajo la melodía) → P5;
  - escalera de compases iguales hacia el clímax → la subida por miembros desiguales;
  - acordes graves y cerrados en la m.d. (`[grave cerrado]`).
- De `memoria/perfil-gusto.md`: le gusta lo cantable y familiar, que la melodía vuelva; le pierden los cambios bruscos
  (la b se prepara); finales que se oigan como cierre; el piano cantando un tramo largo (la b); la repetición sin
  cambio le baja la nota (cada vuelta cambia algo debajo); el lento sin contraste le aburre.
