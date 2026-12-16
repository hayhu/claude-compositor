# H8: escucha a ciegas, imitaciones frente a sus modelos

> El juez final de H8 es la escucha del usuario. El falsificador mide lo que ve un experto
> en la partitura. Esta prueba mide lo que oye el usuario: ¿distingue las imitaciones de los
> originales y le gustan igual?

## Qué hay en el kit

`herramientas/evaluacion_ciegas.py montar h8 --autenticidad …` mezcla seis piezas, todas
completas:

| Grupo | Obra | Plantilla | Modelo |
|---|---|---|---|
| imitación | Arioso en re (v3.2) | chelo y piano | Bach |
| imitación | Largo en do (v3.1) | chelo y piano | Vivaldi |
| imitación | Romanza en sol (v2.1) | violín y piano | Dvořák |
| real | Bach, Arioso (BWV 156), arr. Franko | chelo y piano | `repertorio/arioso-bach-franko.ly` |
| real | Vivaldi, Largo del RV 356, arr. Nachéz | violín y piano | `repertorio/largo-vivaldi-nachez.ly` |
| real | Dvořák, op. 75 n.º 1 | violín y piano | `repertorio/escucha/dvorak-op75-1.ly` |

Cada pieza sale con el mismo renderizado:
- FluidSynth y GeneralUser GS;
- volumen igualado con `loudnorm` a −18 LUFS;
- sin metadatos;
- letras repartidas al azar.

La pieza de Dvořák necesitó un envoltorio de audio (`repertorio/escucha/`). Pone los mismos
instrumentos MIDI que el resto y negra = 92, porque la fuente no da metrónomo. La clave
está en `docs/evaluacion-h8/clave.b64`. Tampoco el compositor la ha leído.

En el cuestionario, la columna de grupo es «¿Auténtica o imitación?» (`real` / `imit`). No se
dice cuántas hay de cada clase.

## Lo que se aprende al revelar

- **Si distingue las imitaciones.** Acertar el grupo al 50 % es azar: las imitaciones pasan.
- **La diferencia de nota imitación − real.** Indica si gustan menos aunque engañen.
- **Pareja por pareja.** Cada imitación se compara con su modelo, sobre todo en
  «¿Recuerdas el tema?», que mide el enganche: `docs/investigacion/melodias-que-enganchan.md`.
- **Los momentos favorito y más flojo.** Se llevan a `autenticidad.md` y a la memoria (F11).

Cuidado al leer los resultados:
- El Arioso de Bach es muy conocido; si el usuario lo reconoce, cuenta como reconocido.
- Las duraciones van de 1:28 a 3:31: la longitud no debería delatar el grupo.
- El Largo y el arioso cambiaron un poco después de su última ronda del falsificador.

## Estado

- Kit montado: `salida/evaluacion-h8/pieza-A.mp3` … `pieza-F.mp3`.
- Cuestionario: `docs/evaluacion-h8/cuestionario.md`.
- **Escuchado (14-12-2026)**. Acierto: 3 de 5 piezas no reconocidas (60 %). El Arioso en re
  pasó por auténtico; la Romanza y el Largo en do fueron detectados. El Largo de Vivaldi
  auténtico se tomó por imitación. Detalle en `docs/evaluacion-h8/resultados.md`.

## Segundo kit, `h8b` (14-12-2026)

Tras la escucha del kit `h8`, el usuario notó que las dos imitaciones detectadas «eran parecidas en la
forma que estaban hechas» y que «les faltaba algo original». Las dos se rehicieron siguiendo la regla
«la línea primero»: primero el esqueleto de la melodía y del bajo, y después todo lo demás. Rondas del
falsificador en `obras/<obra>/falsificador/`.

| Pieza | Versión | Falsificador | Crítica |
|---|---|---|---|
| Largo en do | v6 (sin el ritmo lombardo) | 40 % la v5; 75 % la v6, con 4 pares válidos | 3,1 |
| Romanza en sol | v10 (extracto de la v7) | v7 60 % · v8 80 % · v9 100 % | 3,1 |

- **Kit:** `salida/evaluacion-h8b/pieza-A.mp3` … `pieza-D.mp3`. Son 4 piezas: las dos imitaciones y
  dos modelos auténticos que el usuario no ha oído (Vivaldi RV 310, Largo; Dvořák op. 75 n.º 4).
- **Cuestionario:** `docs/evaluacion-h8b/cuestionario.md`.
- **Clave:** `docs/evaluacion-h8b/clave.b64`.
- **Escuchado (14-12-2026).** Resultados en `docs/evaluacion-h8b/resultados.md`.

| Pieza | Qué era | Nota | Respuesta |
|---|---|---:|---|
| A | Dvořák, op. 75 n.º 4 (auténtica) | 2 («repetitiva, parece siempre lo mismo») | imit |
| B | Vivaldi, RV 310, Largo (auténtico) | 3 | imit |
| C | Romanza en sol v10 (imitación) | 3 | imit |
| D | Largo en do v6 (imitación) | 3 («quizá la que más me gusta, un 3 bien dado») | imit |

**Lectura.**
- **El usuario no distingue el grupo.** Llamó imitación a las cuatro: acierta 2 de 4, lo que da el azar.
- **Las imitaciones gustan igual o más que sus modelos.** Media de 3,0 frente a 2,5. La pieza que más
  gustó es una imitación (el Largo) y la que menos, un Dvořák auténtico.
- **Comparación con el kit `h8`:** allí detectó la Romanza y el Largo. Aquí ya no se separan de los
  modelos, ni por autenticidad ni por gusto.

**Reservas.**
- Son dos parejas y una nota global por pieza: es una señal, no una prueba.
- Que las llamara imitación a todas puede venir de saber que el kit tiene imitaciones. También el
  render MIDI (GeneralUser GS) iguala mucho el sonido y quita a las auténticas su interpretación.
- La nota baja del Dvořák auténtico, por repetitivo, recuerda que el gusto del usuario no es lo mismo
  que la autenticidad. Pedirle «más original» a una imitación es pedirle algo que el modelo no siempre
  tiene.
